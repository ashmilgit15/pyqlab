#!/usr/bin/env python3
"""Render +1 Chemistry PYQ & Answer Key PDF pages to PNGs and inventory embedded images.

Authoring aid only (never shipped).  Outputs:
    build/chem/pages/chNN/q-pPP.png
    build/chem/pages/chNN/key-pPP.png
    build/chem/images_inventory.json
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF is required: pip install pymupdf")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF_DIR = ROOT / "chem_until_redox"
DEFAULT_OUT_DIR = ROOT / "build" / "chem"

FILE_RE = re.compile(r"^(\d{2})\s+(.+?)\s+-\s+(Questions|Answer Key)\.pdf$", re.IGNORECASE)

UNIT_TITLES: dict[int, str] = {
    1: "Some Basic Concepts of Chemistry",
    2: "Structure of Atom",
    3: "Classification of Elements and Periodicity in Properties",
    4: "Chemical Bonding and Molecular Structure",
    5: "Thermodynamics",
    6: "Equilibrium",
    7: "Redox Reactions",
}


def parse_filename(path: Path) -> tuple[int, str, str]:
    m = FILE_RE.match(path.name)
    if not m:
        raise ValueError(f"Unexpected PDF filename: {path.name}")
    chapter = int(m.group(1))
    title = UNIT_TITLES.get(chapter, m.group(2).strip())
    kind = "q" if m.group(3).lower() == "questions" else "key"
    return chapter, title, kind


def classify_noise(*, width: int, height: int, global_count: int) -> str | None:
    """Return a noise reason if image is the shared watermark or a rule/spacer, else None."""
    if width <= 4 or height <= 4:
        return "tiny_spacer"
    if (width >= 400 and height <= 4) or (height >= 400 and width <= 4):
        return "watermark_rule"
    if (width == 1080 and height == 1080) or global_count >= 10:
        return "shared_watermark"
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Export Chemistry PDF pages to PNGs and inventory images.")
    parser.add_argument("--pdf-dir", type=Path, default=DEFAULT_PDF_DIR, help="Directory with Chemistry PDFs.")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output base directory.")
    parser.add_argument("--dpi", type=int, default=175, help="Render DPI (recommended 150-200).")
    parser.add_argument("--skip-render", action="store_true", help="Only rebuild images_inventory.json.")
    args = parser.parse_args()

    pdf_dir = args.pdf_dir if args.pdf_dir.is_absolute() else ROOT / args.pdf_dir
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    pdfs = sorted(pdf_dir.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"No PDFs found in {pdf_dir}")

    raw_records: list[dict] = []
    md5_counts: collections.Counter[str] = collections.Counter()
    pdf_md5_counts: collections.Counter[tuple[str, str]] = collections.Counter()
    page_counts = {"totalPages": 0, "qPages": 0, "keyPages": 0, "renderedPngs": 0}
    chapter_pages: dict[int, dict] = {}

    for pdf_path in pdfs:
        chapter, title, kind = parse_filename(pdf_path)
        ch_entry = chapter_pages.setdefault(
            chapter,
            {"chapter": chapter, "title": title, "qPages": 0, "keyPages": 0, "images": 0},
        )
        doc = pymupdf.open(pdf_path)
        try:
            ch_dir = pages_dir / f"ch{chapter:02d}"
            ch_dir.mkdir(parents=True, exist_ok=True)
            for page_no, page in enumerate(doc, start=1):
                page_counts["totalPages"] += 1
                if kind == "q":
                    page_counts["qPages"] += 1
                    ch_entry["qPages"] += 1
                else:
                    page_counts["keyPages"] += 1
                    ch_entry["keyPages"] += 1

                png_path = ch_dir / f"{kind}-p{page_no:02d}.png"
                if not args.skip_render:
                    pix = page.get_pixmap(dpi=args.dpi, alpha=False)
                    pix.save(png_path)
                page_counts["renderedPngs"] += 1

                seen_xrefs: set[int] = set()
                for img in page.get_images(full=True):
                    xref = int(img[0])
                    if xref in seen_xrefs:
                        continue
                    seen_xrefs.add(xref)
                    width, height = int(img[2]), int(img[3])
                    rects = [
                        tuple(round(v, 2) for v in (r.x0, r.y0, r.x1, r.y1))
                        for r in page.get_image_rects(xref)
                    ]
                    extracted = doc.extract_image(xref)
                    digest = hashlib.md5(extracted["image"]).hexdigest()[:12]
                    md5_counts[digest] += 1
                    pdf_md5_counts[(pdf_path.name, digest)] += 1
                    raw_records.append(
                        {
                            "chapter": chapter,
                            "chapterTitle": title,
                            "kind": kind,
                            "pdf": pdf_path.name,
                            "page": page_no,
                            "pageImage": png_path.relative_to(ROOT).as_posix(),
                            "xref": xref,
                            "width": width,
                            "height": height,
                            "ext": extracted.get("ext", "png"),
                            "bboxes": [list(r) for r in rects],
                            "md5": digest,
                        }
                    )
        finally:
            doc.close()

    images: list[dict] = []
    excluded: list[dict] = []
    for rec in raw_records:
        reason = classify_noise(
            width=rec["width"],
            height=rec["height"],
            global_count=md5_counts[rec["md5"]],
        )
        entry = {
            "chapter": rec["chapter"],
            "chapterTitle": rec["chapterTitle"],
            "kind": rec["kind"],
            "pdf": rec["pdf"],
            "page": rec["page"],
            "pageImage": rec["pageImage"],
            "xref": rec["xref"],
            "width": rec["width"],
            "height": rec["height"],
            "ext": rec["ext"],
            "bboxes": rec["bboxes"],
            "md5": rec["md5"],
            "occurrencesInPdf": pdf_md5_counts[(rec["pdf"], rec["md5"])],
            "occurrencesAcrossPdfs": md5_counts[rec["md5"]],
        }
        if reason:
            entry["excludedReason"] = reason
            excluded.append(entry)
        else:
            images.append(entry)
            chapter_pages[rec["chapter"]]["images"] += 1

    unique_md5s = sorted({d["md5"] for d in images})
    pages_with_images = sorted({(d["chapter"], d["kind"], d["page"]) for d in images})
    inventory = {
        "dpi": args.dpi,
        "pdfCount": len(pdfs),
        **page_counts,
        "imagePlacements": len(images),
        "uniqueImageCount": len(unique_md5s),
        "excludedNoiseCount": len(excluded),
        "pagesWithImagesCount": len(pages_with_images),
        "chapters": [chapter_pages[c] for c in sorted(chapter_pages)],
        "images": images,
        "excluded": excluded,
    }

    inv_path = out_dir / "images_inventory.json"
    inv_path.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Exported {page_counts['renderedPngs']} page PNGs at {args.dpi} DPI "
        f"(q={page_counts['qPages']}, key={page_counts['keyPages']}); "
        f"image_placements={len(images)} (unique={len(unique_md5s)}), excluded_noise={len(excluded)}"
    )
    for ch in inventory["chapters"]:
        print(
            f"  Ch{ch['chapter']:02d} {ch['title']:<55} "
            f"q={ch['qPages']:>2} key={ch['keyPages']:>2} total={ch['qPages'] + ch['keyPages']:>2} images={ch['images']:>2}"
        )
    print(f"Written: {inv_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

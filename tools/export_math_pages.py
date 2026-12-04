#!/usr/bin/env python3
"""Render Maths PYQ & Answer Key PDF pages to PNGs and inventory embedded images.

Outputs:
    build/maths/pages/chNN/pyq_pPP.png
    build/maths/pages/chNN/key_pPP.png
    build/maths/images_inventory.json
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
DEFAULT_PDF_DIR = ROOT / "math_pyq_until_limits_and_derivatives"
DEFAULT_OUT_DIR = ROOT / "build" / "maths"

FILE_RE = re.compile(r"^Ch(\d{2})\s+(.+?)\s+-\s+(PYQ|Answer Key)\.pdf$", re.IGNORECASE)


def parse_filename(path: Path) -> tuple[int, str, str]:
    m = FILE_RE.match(path.name)
    if not m:
        raise ValueError(f"Unexpected PDF filename: {path.name}")
    chapter = int(m.group(1))
    title = m.group(2).strip()
    kind = "pyq" if m.group(3).lower() == "pyq" else "key"
    return chapter, title, kind


def classify_noise(
    *,
    width: int,
    height: int,
    page_no: int,
    total_pages: int,
    rects: list[tuple[float, float, float, float]],
    page_width: float,
    page_height: float,
    global_count: int,
) -> str | None:
    """Return a noise reason if image is a watermark/banner/rule/quote card, else None."""
    if width <= 4 or height <= 4:
        return "tiny_spacer"
    if (width >= 400 and height <= 4) or (height >= 400 and width <= 4):
        return "watermark_rule"
    for x0, y0, x1, y1 in rects:
        if x0 < -10 or y0 < -10:
            return "offpage_watermark"
        span_w = x1 - x0
        span_h = y1 - y0
        # Full-width top-of-page-1 syllabus/chapter banner
        if page_no == 1 and span_w >= page_width * 0.78 and y0 <= 180 and span_h <= 220:
            return "page1_banner"
        # Decorative APJ Abdul Kalam quote card in bottom-right of final page
        if page_no == total_pages and x0 >= 370 and y0 >= 530 and span_w <= 220 and span_h <= 210:
            return "decorative_quote_card"
    if global_count >= 5 and (width <= 8 or height <= 8 or (width >= 400 and height <= 10)):
        return "repeated_watermark"
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Export Maths PDF pages to PNGs and inventory images.")
    parser.add_argument("--pdf-dir", type=Path, default=DEFAULT_PDF_DIR, help="Directory with Maths PDFs.")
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

    # Pass 1: collect image metadata & cross-PDF hash frequencies
    raw_records: list[dict] = []
    md5_counts: collections.Counter[str] = collections.Counter()
    pdf_md5_counts: collections.Counter[tuple[str, str]] = collections.Counter()
    page_counts = {"totalPages": 0, "pyqPages": 0, "keyPages": 0, "renderedPngs": 0}
    chapter_pages: dict[int, dict] = {}

    for pdf_path in pdfs:
        chapter, title, kind = parse_filename(pdf_path)
        ch_entry = chapter_pages.setdefault(
            chapter,
            {"chapter": chapter, "title": title, "pyqPages": 0, "keyPages": 0, "diagrams": 0},
        )
        doc = pymupdf.open(pdf_path)
        try:
            ch_dir = pages_dir / f"ch{chapter:02d}"
            ch_dir.mkdir(parents=True, exist_ok=True)
            for page_no, page in enumerate(doc, start=1):
                page_counts["totalPages"] += 1
                if kind == "pyq":
                    page_counts["pyqPages"] += 1
                    ch_entry["pyqPages"] += 1
                else:
                    page_counts["keyPages"] += 1
                    ch_entry["keyPages"] += 1

                png_path = ch_dir / f"{kind}_p{page_no:02d}.png"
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
                            "totalPages": len(doc),
                            "pageImage": png_path.relative_to(ROOT).as_posix(),
                            "xref": xref,
                            "width": width,
                            "height": height,
                            "ext": extracted.get("ext", "png"),
                            "bboxes": [list(r) for r in rects],
                            "pageWidth": round(page.rect.width, 2),
                            "pageHeight": round(page.rect.height, 2),
                            "md5": digest,
                        }
                    )
        finally:
            doc.close()

    diagrams: list[dict] = []
    excluded: list[dict] = []
    for rec in raw_records:
        reason = classify_noise(
            width=rec["width"],
            height=rec["height"],
            page_no=rec["page"],
            total_pages=rec["totalPages"],
            rects=[tuple(b) for b in rec["bboxes"]],
            page_width=rec["pageWidth"],
            page_height=rec["pageHeight"],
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
            diagrams.append(entry)
            chapter_pages[rec["chapter"]]["diagrams"] += 1

    pages_with_diagrams = sorted({(d["chapter"], d["kind"], d["page"]) for d in diagrams})
    inventory = {
        "dpi": args.dpi,
        "pdfCount": len(pdfs),
        **page_counts,
        "diagramCount": len(diagrams),
        "excludedNoiseCount": len(excluded),
        "pagesWithDiagramsCount": len(pages_with_diagrams),
        "chapters": [chapter_pages[c] for c in sorted(chapter_pages)],
        "diagrams": diagrams,
        "excluded": excluded,
    }

    inv_path = out_dir / "images_inventory.json"
    inv_path.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Exported {page_counts['renderedPngs']} page PNGs at {args.dpi} DPI; "
        f"diagrams={len(diagrams)}, excluded_noise={len(excluded)}"
    )
    print(f"Written: {inv_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

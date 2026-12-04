#!/usr/bin/env python3
"""Render +1 Physics PYQ, solved QB, and March QP/Key PDF pages (Units 1-9) to PNGs
and inventory embedded images.

Authoring aid only (never shipped). Outputs under build/phys/:
    pages/aneesh/pPP.png                  (pp. 1-69: pre-2023 Ch 1-10 -> Units 1-9)
    pages/saju/pPP.png                    (pp. 1-31: pre-2023 Ch 1-10 -> Units 1-9)
    pages/kamil/chNN/pPP.png              (all pages of 07..15_kamil_ch01..ch09.pdf)
    pages/apt_kozhikode/pPP.png           (pp. 2-42: Units 1-9)
    pages/apt_numerical/pPP.png           (pp. 2-41: Units 1-9)
    pages/hspta/pPP.png                   (pp. 1-138: Units 1-9)
    pages/march/YYYY_qp/pPP.png           (English pages for 2021-2024; all pages for 2025-2026)
    pages/march/YYYY_key/pPP.png          (all pages for 2017-2026 Answer Keys)
    images_inventory.json
    pages_manifest.json
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF is required: pip install pymupdf")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF_DIR = ROOT / "phy_pyq_until_mech_properties_of_fluids"
DEFAULT_OUT_DIR = ROOT / "build" / "phys"

# Page ranges per source for Units 1-9
ANEESH_UNIT_PAGES: dict[int, list[int]] = {
    1: list(range(1, 9)),     # p1-2 Physical World (pre-2023 Ch 1), p3-8 Units & Measurements
    2: list(range(9, 18)),    # p17 shared with Ch 4
    3: list(range(17, 25)),
    4: list(range(25, 32)),
    5: list(range(32, 39)),
    6: list(range(39, 47)),
    7: list(range(47, 54)),
    8: list(range(54, 60)),
    9: list(range(60, 70)),
}

SAJU_UNIT_PAGES: dict[int, list[int]] = {
    1: [1, 2, 3],
    2: [4, 5, 6],
    3: [7, 8, 9, 10],
    4: [11, 12, 13],
    5: [14, 15, 16, 17],
    6: [18, 19, 20, 21],
    7: [21, 22, 23, 24],
    8: [25, 26],
    9: [27, 28, 29, 30, 31],
}

APT_KOZHIKODE_UNIT_PAGES: dict[int, list[int]] = {
    1: list(range(2, 6)),
    2: list(range(6, 11)),
    3: list(range(11, 14)),
    4: list(range(14, 19)),
    5: list(range(19, 22)),
    6: list(range(22, 28)),
    7: list(range(28, 33)),
    8: list(range(33, 35)),
    9: list(range(35, 43)),
}

APT_NUMERICAL_UNIT_PAGES: dict[int, list[int]] = {
    1: list(range(2, 9)),
    2: list(range(9, 15)),
    3: list(range(15, 20)),
    4: list(range(20, 24)),
    5: list(range(24, 27)),
    6: list(range(27, 31)),
    7: list(range(31, 34)),
    8: list(range(34, 36)),
    9: list(range(36, 42)),
}

HSPTA_UNIT_PAGES: dict[int, list[int]] = {
    1: list(range(1, 14)),
    2: list(range(14, 40)),
    3: list(range(40, 55)),
    4: list(range(55, 72)),
    5: list(range(72, 87)),
    6: list(range(87, 102)),
    7: list(range(102, 114)),
    8: list(range(114, 122)),
    9: list(range(122, 139)),
}


def classify_noise(*, width: int, height: int, global_count: int, md5_digest: str) -> str | None:
    if width <= 4 or height <= 4:
        return "tiny_spacer"
    if (width >= 400 and height <= 4) or (height >= 400 and width <= 4):
        return "watermark_rule"
    if md5_digest.startswith("13f777a869") or (width == 1080 and height == 1080) or global_count >= 15:
        return "shared_watermark"
    return None


def pages_for_unit_map(unit_map: dict[int, list[int]], unit_filter: int | None) -> list[int]:
    if unit_filter is not None:
        return sorted(set(unit_map.get(unit_filter, [])))
    all_p: set[int] = set()
    for plist in unit_map.values():
        all_p.update(plist)
    return sorted(all_p)


def unit_tags_for_page(unit_map: dict[int, list[int]], pno: int) -> list[int]:
    return sorted(u for u, plist in unit_map.items() if pno in plist)


def build_jobs(pdf_dir: Path, sources: set[str], unit_filter: int | None) -> list[dict]:
    jobs: list[dict] = []

    if "aneesh" in sources:
        p = pdf_dir / "03_aneesh_g_pyqs.pdf"
        if p.exists():
            jobs.append(
                {
                    "source": "aneesh",
                    "pdf": p,
                    "subDir": Path("aneesh"),
                    "pages": pages_for_unit_map(ANEESH_UNIT_PAGES, unit_filter),
                    "unitMap": ANEESH_UNIT_PAGES,
                }
            )

    if "saju" in sources:
        p = pdf_dir / "04_saju_k_john_pyqs.pdf"
        if p.exists():
            jobs.append(
                {
                    "source": "saju",
                    "pdf": p,
                    "subDir": Path("saju"),
                    "pages": pages_for_unit_map(SAJU_UNIT_PAGES, unit_filter),
                    "unitMap": SAJU_UNIT_PAGES,
                }
            )

    if "kamil" in sources:
        units = [unit_filter] if unit_filter is not None else list(range(1, 10))
        for u in units:
            p = pdf_dir / f"{u + 6:02d}_kamil_ch{u:02d}.pdf"
            if p.exists():
                doc = pymupdf.open(p)
                n_pp = len(doc)
                doc.close()
                jobs.append(
                    {
                        "source": "kamil",
                        "pdf": p,
                        "subDir": Path("kamil") / f"ch{u:02d}",
                        "pages": list(range(1, n_pp + 1)),
                        "fixedUnit": u,
                    }
                )

    if "apt_kozhikode" in sources:
        p = pdf_dir / "05_apt_kozhikode_solved_pyq_2021_2025.pdf"
        if p.exists():
            jobs.append(
                {
                    "source": "apt_kozhikode",
                    "pdf": p,
                    "subDir": Path("apt_kozhikode"),
                    "pages": pages_for_unit_map(APT_KOZHIKODE_UNIT_PAGES, unit_filter),
                    "unitMap": APT_KOZHIKODE_UNIT_PAGES,
                }
            )

    if "apt_numerical" in sources:
        p = pdf_dir / "06_apt_numerical_qa_2026.pdf"
        if p.exists():
            jobs.append(
                {
                    "source": "apt_numerical",
                    "pdf": p,
                    "subDir": Path("apt_numerical"),
                    "pages": pages_for_unit_map(APT_NUMERICAL_UNIT_PAGES, unit_filter),
                    "unitMap": APT_NUMERICAL_UNIT_PAGES,
                }
            )

    if "hspta" in sources:
        p = pdf_dir / "02_hspta_malappuram_solved_qb.pdf"
        if p.exists():
            jobs.append(
                {
                    "source": "hspta",
                    "pdf": p,
                    "subDir": Path("hspta"),
                    "pages": pages_for_unit_map(HSPTA_UNIT_PAGES, unit_filter),
                    "unitMap": HSPTA_UNIT_PAGES,
                }
            )

    if "march" in sources:
        march_dir = pdf_dir / "march_papers"
        if march_dir.exists():
            for yr in range(2021, 2027):
                qp = march_dir / f"march_{yr}_qp.pdf"
                if qp.exists():
                    doc = pymupdf.open(qp)
                    if yr <= 2024:
                        # Page 1 (header/instructions) + English even pages with substantial text
                        pnos = [1] + [
                            pno
                            for pno in range(2, len(doc) + 1, 2)
                            if sum(1 for c in doc[pno - 1].get_text("text") if 0xF100 <= ord(c) <= 0xF1FF) == 0
                            and len(doc[pno - 1].get_text("text").strip()) >= 80
                        ]
                    else:
                        pnos = list(range(1, len(doc) + 1))
                    doc.close()
                    jobs.append(
                        {
                            "source": f"march_{yr}_qp",
                            "pdf": qp,
                            "subDir": Path("march") / f"{yr}_qp",
                            "pages": pnos,
                        }
                    )
            for yr in range(2017, 2027):
                kp = march_dir / f"march_{yr}_key.pdf"
                if kp.exists():
                    doc = pymupdf.open(kp)
                    pnos = list(range(1, len(doc) + 1))
                    doc.close()
                    jobs.append(
                        {
                            "source": f"march_{yr}_key",
                            "pdf": kp,
                            "subDir": Path("march") / f"{yr}_key",
                            "pages": pnos,
                        }
                    )

    return jobs


def main() -> None:
    parser = argparse.ArgumentParser(description="Export Physics PDF pages (Units 1-9) to PNGs and inventory images.")
    parser.add_argument("--pdf-dir", type=Path, default=DEFAULT_PDF_DIR)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--dpi", type=int, default=170, help="Render DPI (160-175 recommended).")
    parser.add_argument(
        "--sources",
        nargs="+",
        default=["aneesh", "kamil", "apt_kozhikode", "march", "apt_numerical", "hspta", "saju"],
        help="Subset of sources: aneesh saju kamil apt_kozhikode apt_numerical hspta march",
    )
    parser.add_argument("--unit", type=int, choices=range(1, 10), help="Render only pages for Unit 1-9.")
    parser.add_argument("--skip-render", action="store_true", help="Only rebuild JSON manifests.")
    parser.add_argument("--skip-existing", action="store_true", help="Skip rendering PNGs that already exist.")
    args = parser.parse_args()

    pdf_dir = args.pdf_dir if args.pdf_dir.is_absolute() else ROOT / args.pdf_dir
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    jobs = build_jobs(pdf_dir, set(args.sources), args.unit)
    if not jobs:
        sys.exit(f"No matching PDF jobs found in {pdf_dir}")

    raw_records: list[dict] = []
    md5_counts: collections.Counter[str] = collections.Counter()
    pdf_md5_counts: collections.Counter[tuple[str, str]] = collections.Counter()
    rendered_pages: list[dict] = []
    source_counts: collections.Counter[str] = collections.Counter()

    for job in jobs:
        pdf_path: Path = job["pdf"]
        dest_dir = pages_dir / job["subDir"]
        dest_dir.mkdir(parents=True, exist_ok=True)
        doc = pymupdf.open(pdf_path)
        try:
            pad = 3 if len(doc) >= 100 else 2
            for pno in job["pages"]:
                if pno < 1 or pno > len(doc):
                    continue
                page = doc[pno - 1]
                png_path = dest_dir / f"p{pno:0{pad}d}.png"
                if not args.skip_render and not (args.skip_existing and png_path.exists()):
                    pix = page.get_pixmap(dpi=args.dpi, alpha=False)
                    pix.save(png_path)
                source_counts[job["source"]] += 1

                units_for_pg = (
                    [job["fixedUnit"]]
                    if "fixedUnit" in job
                    else (unit_tags_for_page(job["unitMap"], pno) if "unitMap" in job else [])
                )
                rel_png = png_path.relative_to(ROOT).as_posix()
                rendered_pages.append(
                    {
                        "source": job["source"],
                        "pdf": pdf_path.name,
                        "page": pno,
                        "units": units_for_pg,
                        "png": rel_png,
                    }
                )

                info_by_xref: dict[int, list[tuple[float, float, float, float]]] = collections.defaultdict(list)
                try:
                    for info in page.get_image_info(xrefs=True):
                        ixref = int(info.get("xref", 0) or 0)
                        bbox = info.get("bbox")
                        if ixref and bbox:
                            info_by_xref[ixref].append(tuple(round(v, 2) for v in bbox))
                except Exception:
                    pass

                seen_xrefs: set[int] = set()
                for img in page.get_images(full=True):
                    xref = int(img[0])
                    if xref in seen_xrefs:
                        continue
                    seen_xrefs.add(xref)
                    width, height = int(img[2]), int(img[3])
                    rects = info_by_xref.get(xref, [])
                    if not rects:
                        try:
                            rects = [
                                tuple(round(v, 2) for v in (r.x0, r.y0, r.x1, r.y1))
                                for r in page.get_image_rects(xref)
                            ]
                        except Exception:
                            rects = []
                    try:
                        extracted = doc.extract_image(xref)
                        digest = hashlib.md5(extracted["image"]).hexdigest()[:12]
                        ext = extracted.get("ext", "png")
                    except Exception:
                        digest = f"err-{xref}"
                        ext = "unknown"
                    md5_counts[digest] += 1
                    pdf_md5_counts[(pdf_path.name, digest)] += 1
                    raw_records.append(
                        {
                            "source": job["source"],
                            "pdf": pdf_path.name,
                            "page": pno,
                            "units": units_for_pg,
                            "pageImage": rel_png,
                            "xref": xref,
                            "width": width,
                            "height": height,
                            "ext": ext,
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
            md5_digest=rec["md5"],
        )
        entry = {
            **rec,
            "occurrencesInPdf": pdf_md5_counts[(rec["pdf"], rec["md5"])],
            "occurrencesAcrossPdfs": md5_counts[rec["md5"]],
        }
        if reason:
            entry["excludedReason"] = reason
            excluded.append(entry)
        else:
            images.append(entry)

    manifest = {
        "dpi": args.dpi,
        "totalRenderedPngs": len(rendered_pages),
        "countsBySource": dict(sorted(source_counts.items())),
        "pages": rendered_pages,
    }
    inv = {
        "dpi": args.dpi,
        "totalRenderedPngs": len(rendered_pages),
        "imagePlacements": len(images),
        "uniqueImageCount": len({d["md5"] for d in images}),
        "excludedNoiseCount": len(excluded),
        "images": images,
        "excluded": excluded,
    }

    (out_dir / "pages_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (out_dir / "images_inventory.json").write_text(
        json.dumps(inv, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(
        f"Exported {len(rendered_pages)} page PNGs at {args.dpi} DPI "
        f"(image_placements={len(images)}, unique={inv['uniqueImageCount']}, excluded_noise={len(excluded)})"
    )
    for src, cnt in sorted(source_counts.items()):
        print(f"  {src:<18}: {cnt:>3} pages")


if __name__ == "__main__":
    main()

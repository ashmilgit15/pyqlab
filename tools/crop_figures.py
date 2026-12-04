#!/usr/bin/env python3
"""Crop / extract figures from PDF 2 into assets/figures/.

Reads content/figures.json:

    [
      {"out": "assets/figures/ch02-q07-x-t.png", "xref": 60},
      {"out": "assets/figures/ch02-q19-graphs.png", "xrefs": [68, 69, 70], "gap": 14},
      {"out": "...", "page": 8, "clip": [x0, y0, x1, y1], "dpi": 300}
    ]

The PDF 2 diagrams are separate raster images, so extracting by xref avoids
the page watermark entirely.  Each image is trimmed to its ink and padded.

    python tools/crop_figures.py
    python tools/crop_figures.py --pdf path/to/file.pdf --config content/maths/figures.json --out assets/figures-maths
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from pathlib import Path

try:
    import pymupdf
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("PyMuPDF and Pillow are required")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = Path(r"C:\Users\ashmi\Downloads\Hsslive-xi-physics-pyq-splved-act-kzkkd (1).pdf")
DEFAULT_CONFIG = ROOT / "content" / "figures.json"
PAD = 8
WHITE = 246


def to_image(pix: pymupdf.Pixmap) -> Image.Image:
    image = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGBA")
    canvas = Image.new("RGBA", image.size, (255, 255, 255, 255))
    canvas.alpha_composite(image)
    return canvas.convert("RGB")


def trim(image: Image.Image) -> Image.Image:
    gray = image.convert("L")
    mask = gray.point(lambda p: 0 if p > WHITE else 255)
    box = mask.getbbox()
    if not box:
        return image
    left, top, right, bottom = box
    left = max(0, left - PAD)
    top = max(0, top - PAD)
    right = min(image.width, right + PAD)
    bottom = min(image.height, bottom + PAD)
    return image.crop((left, top, right, bottom))


def resolve_path(raw: str | Path) -> Path:
    path = Path(raw)
    return path if path.is_absolute() else ROOT / path


def resolve_out(entry_out: str, out_dir: Path | None) -> Path:
    if out_dir is None:
        return ROOT / entry_out
    rel_out = Path(entry_out)
    try:
        rel_str = rel_out.as_posix()
        dir_rel = out_dir.relative_to(ROOT).as_posix().rstrip("/") + "/"
        if rel_str.startswith(dir_rel):
            return ROOT / rel_out
    except ValueError:
        pass
    if rel_out.parts and rel_out.parts[0] == "assets":
        return out_dir / rel_out.name
    return out_dir / rel_out


def main() -> None:
    parser = argparse.ArgumentParser(description="Crop / extract figures from a source PDF.")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF, help="Default source PDF path.")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="Path to figures JSON config.")
    parser.add_argument("--out", type=Path, default=None, help="Optional output directory override.")
    args = parser.parse_args()

    config_path = resolve_path(args.config)
    default_pdf = resolve_path(args.pdf)
    out_dir = resolve_path(args.out) if args.out is not None else None

    if not config_path.exists():
        sys.exit(f"missing config: {config_path}")
    entries = json.loads(config_path.read_text(encoding="utf-8"))

    docs: dict[Path, pymupdf.Document] = {}

    def get_doc(pdf_path: Path) -> pymupdf.Document:
        if pdf_path not in docs:
            if not pdf_path.exists():
                sys.exit(f"missing pdf: {pdf_path}")
            docs[pdf_path] = pymupdf.open(pdf_path)
        return docs[pdf_path]

    try:
        for entry in entries:
            pdf_path = resolve_path(entry["pdf"]) if "pdf" in entry else default_pdf
            doc = get_doc(pdf_path)
            out = resolve_out(entry["out"], out_dir)
            out.parent.mkdir(parents=True, exist_ok=True)

            if "xrefs" in entry:
                parts = []
                for xref in entry["xrefs"]:
                    parts.append(trim(to_image(pymupdf.Pixmap(doc, xref))))
                gap = int(entry.get("gap", 12))
                width = sum(p.width for p in parts) + gap * (len(parts) - 1)
                height = max(p.height for p in parts)
                canvas = Image.new("RGB", (width, height), "white")
                x = 0
                for part in parts:
                    canvas.paste(part, (x, 0))
                    x += part.width + gap
                image = canvas
            elif "xref" in entry:
                image = trim(to_image(pymupdf.Pixmap(doc, entry["xref"])))
            elif "page" in entry and "clip" in entry:
                page = doc[int(entry["page"]) - 1]
                clip = pymupdf.Rect(*entry["clip"])
                pix = page.get_pixmap(clip=clip, dpi=int(entry.get("dpi", 300)))
                image = trim(to_image(pix))
            else:
                raise SystemExit(f"bad figure entry: {entry}")

            image.save(out, "PNG", optimize=True)
            print(f"{out.relative_to(ROOT)}  {image.width}x{image.height}  {out.stat().st_size // 1024} KB")
    finally:
        for doc in docs.values():
            doc.close()


if __name__ == "__main__":
    main()

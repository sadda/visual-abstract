"""Cut a rectangular region out of the first page of a PDF, as a vector PDF (text, paths and images stay as they are).

Usage: python pdf_region.py <in.pdf> <out.pdf> x0 y0 x1 y1 [--remove-images XREF,XREF,...] [--list-images]

Coordinates are in pt from the top left corner of the page. --remove-images blanks the given images first (e.g. a
decorative background); --list-images prints the images of the page with their xref and position, and exits.
Typical use: take the content area of an existing poster and place it into another poster. Needs PyMuPDF.
"""

import argparse
from pathlib import Path

import pymupdf


def list_images(page: pymupdf.Page) -> None:
    for img in page.get_images(full=True):
        xref = img[0]
        for r in page.get_image_rects(xref):
            print(f"xref {xref:4d}  {img[2]:5d} x {img[3]:5d} px  at ({r.x0:7.1f}, {r.y0:7.1f}) - ({r.x1:7.1f}, {r.y1:7.1f})")


def cut_region(in_file: Path, out_file: Path, rect: pymupdf.Rect, remove_images: list[int]) -> None:
    src = pymupdf.open(in_file)
    page = src[0]
    for xref in remove_images:
        page.delete_image(xref)
    out = pymupdf.open()
    out_page = out.new_page(width=rect.width, height=rect.height)
    out_page.show_pdf_page(out_page.rect, src, 0, clip=rect)
    out.save(out_file, garbage=4, deflate=True)
    print("wrote", out_file, f"({rect.width:.0f} x {rect.height:.0f} pt)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("in_file", type=Path)
    parser.add_argument("out_file", type=Path, nargs="?")
    parser.add_argument("rect", type=float, nargs="*")
    parser.add_argument("--remove-images", default="")
    parser.add_argument("--list-images", action="store_true")
    args = parser.parse_args()
    if args.list_images:
        list_images(pymupdf.open(args.in_file)[0])
        return
    remove_images = [int(v) for v in args.remove_images.split(",") if v]
    cut_region(args.in_file, args.out_file, pymupdf.Rect(*args.rect), remove_images)


if __name__ == "__main__":
    main()

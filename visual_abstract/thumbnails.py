"""Photo thumbnails for visual abstracts: cut masked animals out of a black background and crop photos to a fixed aspect."""

from pathlib import Path

from PIL import Image, ImageDraw

CARD = (247, 245, 239)  # #f7f5ef, the photo-card fill in icons.py


def cutout(file: Path, size: tuple[int, int] = (400, 300), bg: tuple[int, int, int] = CARD,
           pad: float = 1.06) -> Image.Image:
    """Replace the black background of a masked image by bg, crop to the animal and pad it to the aspect of size."""
    im = Image.open(file).convert("RGB")
    im.thumbnail((900, 900))
    w, h = im.size
    key = (255, 0, 255)  # flood the border-connected black background with a key colour
    step = 15
    seeds = [(x, 0) for x in range(0, w, step)] + [(x, h - 1) for x in range(0, w, step)]
    seeds += [(0, y) for y in range(0, h, step)] + [(w - 1, y) for y in range(0, h, step)]
    for s in seeds:
        if max(im.getpixel(s)) < 40:
            ImageDraw.floodfill(im, s, key, thresh=40)
    px = im.load()
    # background enclosed by the animal (e.g. between the legs): large dark components
    seen = set()
    for y in range(h):
        for x in range(w):
            if (x, y) in seen or px[x, y] == key or max(px[x, y]) >= 40:
                continue
            comp, stack = [], [(x, y)]
            seen.add((x, y))
            while stack:
                cx, cy = stack.pop()
                comp.append((cx, cy))
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and px[nx, ny] != key \
                            and max(px[nx, ny]) < 40:
                        seen.add((nx, ny))
                        stack.append((nx, ny))
            if len(comp) > 1500:
                for p in comp:
                    px[p] = key
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            if px[x, y] == key:
                px[x, y] = bg
            else:
                xs.append(x)
                ys.append(y)
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    im = im.crop((x0, y0, x1 + 1, y1 + 1))
    aspect = size[0] / size[1]
    fw = int(max(im.width, im.height * aspect) * pad)
    fh = int(fw / aspect)
    frame = Image.new("RGB", (fw, fh), bg)
    frame.paste(im, ((fw - im.width) // 2, (fh - im.height) // 2))
    return frame.resize(size, Image.LANCZOS)


def box_frame(im_size: tuple[int, int], box: tuple[float, float, float, float], aspect: float,
              pad: float = 1.1) -> tuple[float, float, float, float]:
    """Frame (x, y, w, h) of the given aspect around box (x, y, w, h), enlarged by pad and kept inside the image."""
    bx, by, bw, bh = box
    w = max(bw, bh * aspect) * pad
    h = w / aspect
    if w > im_size[0]:
        w = im_size[0]
        h = w / aspect
    if h > im_size[1]:
        h = im_size[1]
        w = h * aspect
    x = min(max(bx + bw / 2 - w / 2, 0), im_size[0] - w)
    y = min(max(by + bh / 2 - h / 2, 0), im_size[1] - h)
    return x, y, w, h


def crop_box(im: Image.Image, box: tuple[float, float, float, float], size: tuple[int, int],
             pad: float = 1.1) -> Image.Image:
    """Crop a frame of the aspect of size around box (x, y, w, h), enlarged by pad, then resize."""
    x, y, w, h = box_frame(im.size, box, size[0] / size[1], pad)
    return im.crop((round(x), round(y), round(x + w), round(y + h))).resize(size, Image.LANCZOS)


def crop_to(im: Image.Image, size: tuple[int, int], anchor: tuple[float, float] = (0.5, 0.5)) -> Image.Image:
    """Crop to the aspect of size at the given anchor (0 = left/top, 1 = right/bottom), then resize."""
    aspect = size[0] / size[1]
    w, h = im.size
    if w / h > aspect:
        cw, ch = int(h * aspect), h
    else:
        cw, ch = w, int(w / aspect)
    x0 = int((w - cw) * anchor[0])
    y0 = int((h - ch) * anchor[1])
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize(size, Image.LANCZOS)

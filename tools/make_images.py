#!/usr/bin/env python3
"""Makes the favicon files and the social preview image (assets/og.jpg).

Run from the repository root:  python3 tools/make_images.py <path to the hero photo>
Only needed when the brand mark, the name or the photo changes. Needs Pillow and the Fira Sans font.
"""
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
INK, ACC = (43, 23, 64), (232, 89, 12)


def font(name, size):
    path = subprocess.run(["fc-match", "-f", "%{file}", name], capture_output=True, text=True).stdout
    return ImageFont.truetype(path, size)


def icon(n):
    s = n * 4
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 14 / 64), fill=INK)
    r = s * 13 / 64
    d.ellipse([s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r], fill=ACC)
    return im.resize((n, n), Image.LANCZOS)


def main(photo):
    a = ROOT / "assets"
    (a / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2B1740"/><circle cx="32" cy="32" r="13" fill="#E8590C"/></svg>\n')
    icon(180).save(a / "apple-touch-icon.png")
    icon(32).save(a / "favicon-32.png")
    icon(512).save(a / "icon-512.png")
    icon(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    src = Image.open(photo).convert("RGB")
    w, h, ph_w = 1200, 630, 640
    im = Image.new("RGB", (w, h), INK)
    sc = h / src.height
    ph = src.resize((round(src.width * sc), h), Image.LANCZOS)
    x0 = int(ph.width * 0.31)
    im.paste(ph.crop((x0, 0, x0 + ph_w, h)), (w - ph_w, 0))
    d = ImageDraw.Draw(im)
    big, brand, small = font("Fira Sans:bold", 60), font("Fira Sans:bold", 34), font("Fira Sans", 29)
    d.ellipse([56, 72, 82, 98], fill=ACC)
    d.text((96, 62), "Betaalvergelijker", font=brand, fill=(255, 255, 255))
    y = 190
    for line in ["Wat kost", "betaald worden", "jou per maand?"]:
        d.text((56, y), line, font=big, fill=(255, 255, 255))
        y += 74
    y += 26
    for line in ["Terminal, smartphone, QR-code", "of webshop: de maandkost", "per aanbieder."]:
        d.text((56, y), line, font=small, fill=(226, 214, 236))
        y += 40
    im.save(a / "og.jpg", quality=85, optimize=True, progressive=True)
    print("Wrote favicon files and assets/og.jpg")


if __name__ == "__main__":
    main(sys.argv[1])

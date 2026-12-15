#!/usr/bin/env python3
"""Make the site's icons from the AK mark: favicon.svg, favicon.ico (32px), and apple-touch-icon.png (180px).

Run once, or after the mark or the accent color changes. Needs Pillow; build_site.py doesn't.
The touch icon is a full square because iOS rounds the corners itself.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ACCENT = "#c65d3b"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="{ACCENT}"/><text x="50" y="68" font-size="52" text-anchor="middle" fill="#fff" font-family="Inter Tight, Arial, sans-serif" font-weight="700">AK</text></svg>
"""


def mark(size, circle):
    scale = 4  # draw large, then shrink, for smooth edges
    big = size * scale
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if circle:
        d.ellipse((0, 0, big - 1, big - 1), fill=ACCENT)
    else:
        d.rectangle((0, 0, big, big), fill=ACCENT)
    font = ImageFont.truetype(FONT, int(big * (0.52 if circle else 0.42)))
    d.text((big / 2, big / 2), "AK", font=font, fill="white", anchor="mm")
    return img.resize((size, size), Image.LANCZOS)


def main():
    open(os.path.join(HERE, "favicon.svg"), "w").write(SVG)
    mark(32, True).save(os.path.join(HERE, "favicon.ico"), sizes=[(32, 32)])
    mark(180, False).convert("RGB").save(os.path.join(HERE, "apple-touch-icon.png"), optimize=True)
    print("wrote favicon.svg, favicon.ico, apple-touch-icon.png")


if __name__ == "__main__":
    main()

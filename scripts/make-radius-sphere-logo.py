#!/usr/bin/env python3
"""Builds the RADIUS SPHERE logo from the RADIUS logo.

    python3 scripts/make-radius-sphere-logo.py      # needs Pillow + macOS Helvetica

RADIUS is copied pixel-for-pixel from radius-{wordmark,title}.png; SPHERE is set in
Helvetica Light (the face the RADIUS logo is drawn in) at the same cap height, stroke,
letter spacing and colour.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

IMG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
FONT = ("/System/Library/Fonts/Helvetica.ttc", 4)   # Helvetica Light
SIZE = 206.5        # px: cap height 149, as in the RADIUS logo
SS = 4              # supersampling
BASELINE = 177      # y of the first row below the flat-bottomed letters
LETTERS_X = [23, 190, 384, 567, 677, 861]   # left edges of R A D I U S in the source


def ink_left(ft, ch):
    return ft.getbbox(ch)[0]


def tracking(ft):
    """Letter spacing of the source logo, measured from its R, A, D and U, S (the I is custom)."""
    ts = []
    for a, b, xa, xb in (("R", "A", 23, 190), ("A", "D", 190, 384), ("U", "S", 677, 861)):
        natural = ft.getlength(a) + ink_left(ft, b) - ink_left(ft, a)
        ts.append((xb - xa) - natural)
    return sum(ts) / len(ts)


def build(src, dst):
    base = Image.open(os.path.join(IMG, src)).convert("RGBA")
    a = np.array(base)
    color = tuple(int(v) for v in a[a[..., 3] == 255][0][:3])
    ft = ImageFont.truetype(FONT[0], SIZE * SS, index=FONT[1])
    ft1 = ImageFont.truetype(FONT[0], SIZE, index=FONT[1])
    t = tracking(ft1)
    ink_right = 968                                   # right edge of the source S
    rsb_s = ft1.getlength("S") - ft1.getbbox("S")[2]  # S right side bearing
    word_gap = ft1.getlength(" ") + t                 # one tracked space
    x = ink_right + rsb_s + t + word_gap              # pen position for SPHERE
    word = "SPHERE"
    width = int(round(x + sum(ft1.getlength(c) + t for c in word) - t + 23))
    mask = Image.new("L", (width * SS, base.height * SS), 0)
    d = ImageDraw.Draw(mask)
    for c in word:
        d.text((x * SS, BASELINE * SS), c, font=ft, fill=255, anchor="ls")
        x += ft1.getlength(c) + t
    mask = mask.resize((width, base.height), Image.LANCZOS)
    out = Image.new("RGBA", (width, base.height), color + (0,))
    out.putalpha(mask)
    out.paste(base, (0, 0))                           # RADIUS: untouched source pixels
    # trim the right margin to match the left one (23px)
    right = out.getchannel("A").getbbox()[2]
    out = out.crop((0, 0, right + 23, base.height))
    out.save(os.path.join(IMG, dst), optimize=True)
    print("wrote", dst, out.size, "colour", color, "tracking %.1f" % t)


if __name__ == "__main__":
    build("radius-wordmark.png", "radius-sphere-wordmark.png")
    build("radius-title.png", "radius-sphere-title.png")

#!/usr/bin/env python3
# FileDen - the app icon in each theme's colours, for the home screen (Settings > Theme changes it).
# Reads assets/icon0.png (Montane Mint) and writes assets/icons/<theme>.png (and logo-<theme>.png from logo192.png, for
# the app and the web UI), 512x512 8-bit RGB with only
# the chunks the PS5's own decoder reads (header, image, end). Run it after changing the icon or a theme;
# embed.sh then puts them in theme_icons.h.
# SPDX-License-Identifier: GPL-3.0-or-later
import os, struct, sys, zlib
import numpy as np
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
# id: accent, gradient top-left, bottom-right, top-right glow (the same values as app/ui_core.h's PALS)
THEMES = {
    "classic": (0x8BC8FF, 0x13174D, 0x1A0D42, 0x2961FA),
    "slate": (0xE6E6EA, 0x2A2A2D, 0x161618, 0x9A9AA2),
    "ember": (0xFFB37A, 0x2A1F1C, 0x1A1311, 0xE0703A),
    "ocean": (0x7FDCF0, 0x0F2A33, 0x0A1A22, 0x2AA6C8),
}
MINT_FG = 0x7FD9A6  # the greens the icon is drawn in


def rgb(h):
    return np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255], np.float32) / 255


def rgb2hsv(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn
    h = np.zeros_like(mx)
    m = d > 1e-6
    rr = (mx == r) & m
    gg = (mx == g) & m & ~rr
    bb = m & ~rr & ~gg
    h[rr] = ((g - b)[rr] / d[rr]) % 6
    h[gg] = (b - r)[gg] / d[gg] + 2
    h[bb] = (r - g)[bb] / d[bb] + 4
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    return np.stack([h / 6, s, mx], -1)


def hsv2rgb(a):
    h, s, v = a[..., 0] * 6, a[..., 1], a[..., 2]
    i = np.floor(h) % 6
    f = h - np.floor(h)
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    out = np.zeros(a.shape, np.float32)
    for k, (R, G, B) in enumerate([(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]):
        m = i == k
        out[m, 0], out[m, 1], out[m, 2] = R[m], G[m], B[m]
    return out


def recolour(src, theme):
    acc, g0, g1, glow = theme
    H, W = src.shape[:2]
    hsv = rgb2hsv(src)
    mint = rgb2hsv(rgb(MINT_FG)[None, None])[0, 0]
    yy, xx = np.mgrid[0:H, 0:W]
    t = ((xx + yy) / (W + H))[..., None]
    w = np.clip((hsv[..., 2] - 0.26) / 0.12, 0, 1)[..., None]  # the drawing, lighter than the tile
    dx, dy = (xx - W * 0.85) / (W * 0.75), yy / (H * 0.75)
    lit = np.clip(1 - np.sqrt(dx * dx + dy * dy), 0, 1)[..., None] * 0.35
    a = rgb2hsv(rgb(acc)[None, None])[0, 0]
    fg = hsv.copy()
    fg[..., 0] = (hsv[..., 0] - mint[0] + a[0]) % 1
    fg[..., 1] = np.clip(hsv[..., 1] * (a[1] / 0.42 if a[1] > 0.05 else 0), 0, 1)
    tile = rgb(g0) * (1 - t) + rgb(g1) * t
    tile = tile + (rgb(glow) - tile) * lit
    return (np.clip(hsv2rgb(fg) * w + tile * (1 - w), 0, 1) * 255 + 0.5).astype(np.uint8)


def plain_png(im, path):  # header, one image chunk, end: nothing else
    raw = b"".join(b"\0" + im.tobytes()[y * im.width * 3:(y + 1) * im.width * 3] for y in range(im.height))
    chunk = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", im.width, im.height, 8, 2, 0, 0, 0)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    src = np.asarray(Image.open(os.path.join(root, "assets/icon0.png")).convert("RGB")).astype(np.float32) / 255
    logo = np.asarray(Image.open(os.path.join(root, "assets/logo192.png")).convert("RGBA"))
    out = os.path.join(root, "assets/icons")
    os.makedirs(out, exist_ok=True)
    plain_png(Image.fromarray((src * 255 + 0.5).astype(np.uint8), "RGB"), os.path.join(out, "montane-mint.png"))
    for tid, theme in THEMES.items():
        plain_png(Image.fromarray(recolour(src, theme), "RGB"), os.path.join(out, tid + ".png"))
        # the rounded logo inside the app and the web UI: same colours, the original's see-through corners
        px = recolour(logo[..., :3].astype(np.float32) / 255, theme)
        Image.fromarray(np.dstack([px, logo[..., 3]]), "RGBA").save(os.path.join(out, "logo-" + tid + ".png"), optimize=True)
    print("wrote", ", ".join(sorted(os.listdir(out))))


if __name__ == "__main__":
    sys.exit(main())

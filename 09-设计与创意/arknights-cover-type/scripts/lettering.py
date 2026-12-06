# -*- coding: utf-8 -*-
"""lettering.py — 塞壬式字标与图案件（只依赖 Pillow + numpy）。

CLI:
  python lettering.py --text "Little Wish" --bg bg.jpg --out cover.png \
      --color "#E24A32" --edge "#FFF3E2" --px 200 --ornaments

库:
  make_word(text, font, px, color, ...) -> RGBA     整词连续蒙版（不是逐字贴纸）
  place(canvas, img, x, y, shadow=...)              带整体投影
  sparkle / paper_scrap / tape / halftone / seal    图案件
"""
from __future__ import annotations
import argparse, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 3

# ---------- 字体：按候选路径取第一个存在的 ----------
_CANDS = {
    "latin_serif": [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\georgia.ttf",
                    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"],
    "latin_bold": [r"C:\Windows\Fonts\seguisb.ttf", r"C:\Windows\Fonts\arialbd.ttf",
                   "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "cjk_serif": [r"C:\Windows\Fonts\Source Han Serif SC Heavy (TrueType).ttf",
                  r"C:\Windows\Fonts\NotoSerifSC-VF.ttf", r"C:\Windows\Fonts\simsun.ttc",
                  "/System/Library/Fonts/Supplemental/Songti.ttc",
                  "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"],
    "cjk_brush": [r"C:\Windows\Fonts\STXINGKA.TTF", r"C:\Windows\Fonts\STHUPO.TTF",
                  r"C:\Windows\Fonts\simkai.ttf", "/System/Library/Fonts/Supplemental/Kaiti.ttc"],
    "mono": [r"C:\Windows\Fonts\consola.ttf", "/System/Library/Fonts/Menlo.ttc",
             "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"],
}
FONTS = {}
for k, v in _CANDS.items():
    FONTS[k] = next((p for p in v if os.path.exists(p)), v[-1])


def _noise(w, h, cell, seed):
    rng = np.random.default_rng(seed)
    sw, sh = max(2, int(w / cell)), max(2, int(h / cell))
    a = rng.normal(0, 1, (sh, sw))
    a = (a - a.min()) / (np.ptp(a) + 1e-9)
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.Resampling.BICUBIC)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(max(0.8, cell / 3)))).astype(np.float32) / 127.5 - 1


def _soft(a, r):
    return np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)


def _grow(a, k):
    return a if k <= 0 else np.where(_soft(a, max(1.0, k * 0.55)) > 42, 255.0, 0.0)


def _shrink(a, k):
    return a if k <= 0 else np.where(_soft(a, max(1.0, k * 0.55)) > 213, 255.0, 0.0)


def _warp(arr, amp, cell, seed):
    h, w = arr.shape
    dx = _noise(w, h, cell, seed) * amp[0]
    dy = _noise(w, h, cell, seed + 11) * amp[1]
    yy, xx = np.mgrid[0:h, 0:w]
    return arr[np.clip(yy + dy, 0, h - 1).astype(np.int32), np.clip(xx + dx, 0, w - 1).astype(np.int32)]


def _rgba(arr, color, alpha=255):
    h, w = arr.shape
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = color[:3]
    out[..., 3] = np.clip(arr * (alpha / 255.0), 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def _glyph(ch, font_path, px, ss=SS, pad=0.30):
    f = ImageFont.truetype(font_path, int(px * ss))
    w = int(f.getlength(ch) * 1.2 + px * ss * pad * 2)
    h = int(px * ss * (1 + pad * 2))
    im = Image.new("L", (max(8, w), max(8, h)), 0)
    ImageDraw.Draw(im).text((px * ss * pad * 0.5, px * ss * pad * 0.5), ch, font=f, fill=255)
    bb = im.getbbox()
    return im.crop(bb) if bb else im


def make_word(text, font_path, px, color, edge=(255, 243, 226), edge_w=0.048, weight=0.020,
              gap=-0.005, rot=(-4, 4), rise=0.03, scale=(0.98, 1.03), seed=0,
              wobble=(4, 3), shade=0.24, streak=0.10, ss=SS):
    """整行字合成一张连续蒙版，再统一描边/上色/高光。"""
    rng = np.random.default_rng(seed)
    glyphs, cx, top = [], int(px * ss * 0.2), 0
    for i, ch in enumerate(text):
        m = _glyph(ch, font_path, px, ss)
        s = float(rng.uniform(*scale))
        m = m.resize((max(4, int(m.width * s)), max(4, int(m.height * s))), Image.Resampling.LANCZOS)
        m = m.rotate(float(rng.uniform(*rot)), expand=True, resample=Image.Resampling.BICUBIC)
        glyphs.append((m, cx, int(rise * px * ss * math.sin(i * 1.2))))
        cx += int(m.width * (1 + gap))
        top = max(top, m.height)
    pad = int(px * ss * 0.35)
    W, H = cx + pad * 2, top + pad * 2 + int(px * ss * 0.2)
    canvas = Image.new("L", (W, H), 0)
    for m, x, dy in glyphs:
        layer = Image.new("L", (W, H), 0)
        layer.paste(m, (x + pad, pad + dy))
        canvas = Image.fromarray(np.maximum(np.asarray(canvas), np.asarray(layer)))
    a = np.asarray(canvas).astype(np.float32)
    a = _warp(a, (wobble[0] * ss, wobble[1] * ss), 26 * ss, seed + 3)
    a = np.where(_soft(a, 1.0 * ss) > 96, 255.0, 0.0)
    a = _grow(a, weight * px * ss * 1.6)
    a = np.where(_soft(a, 0.6 * ss) > 108, 255.0, 0.0)

    h, w = a.shape
    ring = np.where(_soft(np.clip(_grow(a, max(1, int(edge_w * px * ss))) - a, 0, 255), 0.4 * ss) > 60, 255.0, 0.0)
    nz = ((_noise(w, h, 8 * ss, seed + 9) * 0.5 + 0.5) * 255).astype(np.uint8)
    strk = np.asarray(Image.fromarray(nz).filter(ImageFilter.BoxBlur((0, max(2, int(h * 0.03)))))).astype(np.float32) / 255.0
    inner = np.clip(a - _shrink(a, int(1.8 * ss)), 0, 255)
    col = np.array(color, dtype=np.float32)
    body = col[None, None, :] * (1 - streak + streak * strk[..., None]) * (1 - shade * inner[..., None] / 255.0)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.alpha_composite(_rgba(ring, edge))
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., :3] = np.clip(body, 0, 255).astype(np.uint8)
    arr[..., 3] = a.astype(np.uint8)
    out.alpha_composite(Image.fromarray(arr, "RGBA"))
    out.alpha_composite(_rgba(np.clip(a - np.roll(a, int(2 * ss), axis=0), 0, 255) * 0.45, (255, 255, 255)))
    return out.resize((max(1, out.width // ss), max(1, out.height // ss)), Image.Resampling.LANCZOS)


def place(canvas, img, x, y, shadow=(26, 14, 18, 0.40), blur=10, dx=4, dy=7):
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        tint = Image.new("RGBA", img.size, tuple(shadow[:3]) + (255,))
        tint.putalpha(img.getchannel("A").point(lambda v: int(v * shadow[3])))
        sh.paste(tint, (int(x + dx), int(y + dy)), tint)
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    canvas.alpha_composite(img, (int(x), int(y)))


def sparkle(size, color, waist=0.16):
    S = size * 3
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pts = []
    for i in range(8):
        ang = i * math.pi / 4 - math.pi / 2
        r = S / 2 * (1.0 if i % 2 == 0 else waist)
        pts.append((S / 2 + r * math.cos(ang) * .96, S / 2 + r * math.sin(ang) * .96))
    ImageDraw.Draw(im).polygon(pts, fill=tuple(color[:3]) + (255,))
    return im.resize((size, size), Image.Resampling.LANCZOS)


def paper_scrap(w, h, color, seed=1, tear=0.05, rot=0):
    """撕纸片：矩形 + 四边锯齿（不是圆形色块）。"""
    W, H = w * 2, h * 2
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    k = max(3, int(min(W, H) * tear))
    n = 16
    pts = []
    for i in range(n):
        pts.append((W * i / n, rng.integers(2, k)))
    for i in range(n):
        pts.append((W - rng.integers(2, k), H * i / n))
    for i in range(n):
        pts.append((W - W * i / n, H - rng.integers(2, k)))
    for i in range(n):
        pts.append((rng.integers(2, k), H - H * i / n))
    ImageDraw.Draw(im).polygon(pts, fill=tuple(color[:3]) + (255,))
    im = im.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    return im.resize((im.width // 2, im.height // 2), Image.Resampling.LANCZOS)


def tape(w, h, color=(236, 224, 200), alpha=205, seed=2, rot=-8):
    W, H = w * 2, h * 2
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, W - 8, H - 8), fill=tuple(color[:3]) + (alpha,))
    rng = np.random.default_rng(seed)
    for y in range(8, H - 8, 6):
        d.line((8, y, 8 + int(rng.integers(-5, 5)), y + 6), fill=(0, 0, 0, 0), width=3)
        d.line((W - 8, y, W - 8 + int(rng.integers(-5, 5)), y + 6), fill=(0, 0, 0, 0), width=3)
    im = im.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    return im.resize((im.width // 2, im.height // 2), Image.Resampling.LANCZOS)


def halftone(w, h, color=(255, 255, 255), pitch=8, alpha=40):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(0, h, pitch):
        for x in range(0, w, pitch):
            r = max(0.6, pitch * 0.26 * (0.4 + 0.6 * x / max(1, w)))
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(color[:3]) + (alpha,))
    return im


def hexc(s, a=255):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--bg", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--color", default="#E24A32")
    ap.add_argument("--edge", default="#FFF3E2")
    ap.add_argument("--px", type=int, default=200)
    ap.add_argument("--ratio", default="1:1")
    ap.add_argument("--x", type=int, default=52)
    ap.add_argument("--y", type=int, default=120)
    ap.add_argument("--font", default="")
    ap.add_argument("--ornaments", action="store_true")
    ap.add_argument("--text2", default="")
    a = ap.parse_args()

    W, H = (1080, 1080) if a.ratio == "1:1" else (1920, 1080) if a.ratio == "16:9" else (1080, 1920)
    bg = Image.open(a.bg).convert("RGB")
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s + .5), int(bg.height * s + .5)), Image.Resampling.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width + W) // 2, (bg.height + H) // 2))
    im = bg.convert("RGBA")

    font = a.font or (FONTS["cjk_serif"] if any("\u4e00" <= c <= "\u9fff" for c in a.text) else FONTS["latin_serif"])
    red, cream = hexc(a.color), hexc(a.edge)

    maxw = W - a.x * 2 - int(W * 0.04)
    words = (a.text + (" " + a.text2 if a.text2 else "")).split()

    def build(px):
        return [make_word(wd, font, px, red[:3], edge=cream[:3], seed=11 + i * 10) for i, wd in enumerate(words)]

    px = a.px
    lines = build(px)
    guard = 0
    while (max(l.width for l in lines) > maxw or sum(l.height for l in lines) * 0.88 > H * 0.50) and px > 56 and guard < 40:
        px = int(px * 0.92); lines = build(px); guard += 1

    block_h = int(sum(l.height for l in lines) * 0.88)
    if a.ornaments:
        sw = int(min(max(l.width for l in lines) * 1.12, W - a.x * 1.4))
        sh_ = int(block_h * 1.10)
        im.alpha_composite(paper_scrap(sw, sh_, hexc("#FAEED8")[:3], seed=5, rot=-3),
                           (max(8, a.x - int(sw * 0.05)), a.y - int(sh_ * 0.05)))

    yy = a.y
    for ln in lines:
        place(im, ln, a.x, yy)
        yy += int(ln.height * 0.88)

    if a.ornaments:
        top = lines[0]
        im.alpha_composite(sparkle(int(px * 0.26), cream[:3]), (a.x + top.width - int(px * 0.12), a.y + int(px * 0.10)))
        im.alpha_composite(sparkle(int(px * 0.13), cream[:3]), (a.x + int(px * 0.55), yy - int(px * 0.28)))
        im.alpha_composite(tape(int(px * 0.8), int(px * 0.24), hexc("#F4E8D0")[:3], 200, rot=-17),
                           (a.x + int(px * 0.32), a.y + int(lines[-1].height * 0.55) + int(lines[-1].height * 0.55)))

    # 厂牌条
    fm = ImageFont.truetype(FONTS["mono"], 12)
    d = ImageDraw.Draw(im)
    m = int(min(W, H) * 0.058)
    label = Image.new("RGBA", (W, 40), (0, 0, 0, 0))
    ImageDraw.Draw(label).text((0, 12), "COVER SERIES", font=ImageFont.truetype(FONTS["latin_bold"], 14), fill=cream[:3] + (200,))
    im.alpha_composite(label, (m, m - 12))
    d.rectangle((m, m + 30, W - m, m + 30), fill=cream[:3] + (60,))

    im.convert("RGB").save(a.out, quality=95)
    print("saved", a.out, im.size)


if __name__ == "__main__":
    main()
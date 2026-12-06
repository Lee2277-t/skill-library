"""Suggest a quiet subtitle region and palette on a 1920x1080 canvas."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

from sub_build import BOTTOM_EDGE, HEIGHT, PALETTES, SIZES, WIDTH, layout, read_cues


def luminance(rgb):
    srgb = np.asarray(rgb, dtype=np.float64) / 255.0
    linear = np.where(srgb <= 0.04045, srgb / 12.92, ((srgb + 0.055) / 1.055) ** 2.4)
    return linear @ np.array([0.2126, 0.7152, 0.0722])


def palette_luminance(value):
    return float(luminance(tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))))


def conservative_contrast(foreground, low, high):
    closest_background = min(high, max(low, foreground))
    light, dark = max(foreground, closest_background), min(foreground, closest_background)
    return (light + 0.05) / (dark + 0.05)


def contrast_mask(pixels, fg):
    contrast = (np.maximum(pixels, fg) + 0.05) / (np.minimum(pixels, fg) + 0.05)
    integral = (contrast < 4.5).cumsum(axis=0, dtype=np.int32).cumsum(axis=1, dtype=np.int32)
    return np.pad(integral, ((1, 0), (1, 0)))


def worst_line_fraction(masks, boxes, y, w, h):
    worst = 0.0
    for role, left, top, width, height in boxes:
        x0, y0 = left * w // WIDTH, (top + y) * h // HEIGHT
        x1 = max(x0 + 1, (left + width) * w // WIDTH)
        y1 = max(y0 + 1, (top + y + height) * h // HEIGHT)
        mask = masks[role]
        count = mask[y1, x1] - mask[y0, x1] - mask[y1, x0] + mask[y0, x0]
        worst = max(worst, count / ((x1 - x0) * (y1 - y0)))
    return worst


def analyze(path, gx=12, gy=8, cues=None, profile="phone", number=True):
    with Image.open(path) as image:
        w, h = image.size
        if not (4 <= gx <= w and 2 <= gy <= h):
            raise ValueError("grid must be at least 4x2 and no larger than the source frame")
        pixels = luminance(image.convert("RGB"))

    cells = []
    for j in range(gy):
        row = []
        for i in range(gx):
            region = pixels[j * h // gy:(j + 1) * h // gy, i * w // gx:(i + 1) * w // gx]
            low, high = np.quantile(region, (0.05, 0.95))
            row.append({
                "i": i, "j": j,
                "mean": float(region.mean()), "std": float(region.std()),
                "p05": float(low), "p95": float(high),
            })
        cells.append(row)

    foregrounds = {palette: {role: palette_luminance(colors[role]) for role in ("JP", "CN")}
                   for palette, colors in PALETTES.items()}
    masks = {palette: {role: contrast_mask(pixels, fg) for role, fg in values.items()}
             for palette, values in foregrounds.items()} if cues else {}
    best = None
    # Layout depends on x; reuse those measurements at every possible y.
    for i in range(gx - 4 + 1):
        x = round(WIDTH * (i / gx + 0.045))
        if cues:
            try:
                lines = [line for *_, lines in layout(cues, (x, 0), profile, number) for line in lines]
            except ValueError:
                continue
            right = max(left + width for _, _, left, _, width, _ in lines)
            height = max(top + size for _, _, _, top, _, size in lines)
            boxes = {(role, left, top, width, size) for role, _, left, top, width, size in lines}
        for j in range(gy - 2 + 1):
            y = round(HEIGHT * (j / gy + 0.035))
            if cues:
                if y + height > BOTTOM_EDGE:
                    continue
                region = pixels[y * h // HEIGHT:max(y * h // HEIGHT + 1, (y + height) * h // HEIGHT),
                                x * w // WIDTH:max(x * w // WIDTH + 1, right * w // WIDTH)]
                low, high = np.quantile(region, (0.05, 0.95))
                std = float(region.std())
            else:
                block = [cell for row in cells[j:j + 2] for cell in row[i:i + 4]]
                low = min(cell["p05"] for cell in block)
                high = max(cell["p95"] for cell in block)
                std = sum(cell["std"] for cell in block) / len(block)
            for palette, values in foregrounds.items():
                contrast = min(conservative_contrast(fg, low, high) for fg in values.values())
                spill = worst_line_fraction(masks[palette], boxes, y, w, h) if cues else 0.0
                passes = contrast >= 4.5 and spill <= 0.005
                score = (passes, -spill, round(contrast - 12 * std - 8 * (high - low), 8), -j, -i)
                if best is None or score > best[0]:
                    best = (score, i, j, x, y, palette, contrast, spill,
                            (right, y + height) if cues else None)

    if best is None:
        list(layout(cues, (0, 0), profile, number))
        raise ValueError("no automatic anchor fits the cue layout; use manual breaks or placement")
    score, i, j, x, y, palette, contrast, spill, bounds = best
    return {
        "image": str(path), "size": [w, h], "canvas": [WIDTH, HEIGHT],
        "anchor": {"x": x, "y": y}, "profile": profile, "number": number,
        "color": palette, "hex": PALETTES[palette]["JP"],
        "contrast": round(float(contrast), 2), "passes": bool(score[0]),
        "worst_line_low_contrast_fraction": round(float(spill), 4) if cues else None,
        "cell": {"i": i, "j": j},
        "bounds": [x, y, *bounds] if bounds else None,
        "cells": cells,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--grid", default="12x8")
    parser.add_argument("--cues", type=Path, help="measure the area the actual cue layout needs")
    parser.add_argument("--profile", choices=SIZES, default="phone")
    parser.add_argument("--no-number", action="store_true")
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    try:
        if args.json and args.json.resolve() in {p.resolve() for p in (args.image, args.cues) if p}:
            raise ValueError("source and JSON output paths must be distinct")
        gx, gy = map(int, args.grid.lower().split("x"))
        result = analyze(args.image, gx, gy, read_cues(args.cues) if args.cues else None, args.profile, not args.no_number)
        if args.json:
            args.json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(2, f"sub_place: {error}\n")
    print(json.dumps({key: value for key, value in result.items() if key != "cells"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

"""Build bilingual ASS and optional SRT from a cue list."""

import argparse
import json
import re
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

WIDTH, HEIGHT = 1920, 1080
RIGHT_EDGE, BOTTOM_EDGE = 1824, 1026
TRACKING = 2
PALETTES = {
    "light": {"JP": "#EDE6D9", "CN": "#D5CDBF", "NUM": "#BFB6A6"},
    "dark": {"JP": "#1E1B18", "CN": "#38322C", "NUM": "#514840"},
}
SIZES = {
    "phone": {"verse": 76, "chorus": 84, "bridge": 76, "outro": 76},
    "desktop": {"verse": 58, "chorus": 78, "bridge": 70, "outro": 56},
}
PARTICLES = "はがをにでともへやの"
NO_LINE_START = PARTICLES + "、。，．！？)]）」』】〉》ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶー〜～…"
ASS_LITERAL = str.maketrans({"\\": "＼", "{": "｛", "}": "｝"})


def read_cues(path):
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("cues must be a nonempty JSON array")
    cues = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) not in (4, 5):
            raise ValueError(f"cue {index}: expected [start, end, JP, CN, section?]")
        start, end, jp, cn, *section = row
        section = section[0] if section else "verse"
        if type(section) is int and section in (0, 1):
            section = "verse"  # Historical cue flags did not select layout sections.
        if not isinstance(section, str) or section not in SIZES["phone"]:
            raise ValueError(f"cue {index}: unknown section {section!r}")
        try:
            start, end = (Decimal(str(t)) for t in (start, end))
        except InvalidOperation:
            raise ValueError(f"cue {index}: use seconds for start and end") from None
        if not (start.is_finite() and end.is_finite() and 0 <= start < end):
            raise ValueError(f"cue {index}: expected 0 <= start < end")
        start_ms, end_ms = (int((t * 1000).to_integral_value(rounding=ROUND_HALF_UP))
                            for t in (start, end))
        if (end_ms + 5) // 10 <= (start_ms + 5) // 10:
            raise ValueError(f"cue {index}: duration disappears at ASS precision")
        if not isinstance(jp, str) or not jp.strip() or not isinstance(cn, str):
            raise ValueError(f"cue {index}: JP must contain text and CN must be a string")
        if cues and start_ms < cues[-1][1]:
            raise ValueError(f"cue {index}: overlaps or precedes the previous cue")
        cues.append((start_ms, end_ms, jp.strip(), cn.strip(), section))
    return cues


def timestamp(ms, srt=False):
    ticks, base = (ms, 1000) if srt else ((ms + 5) // 10, 100)
    seconds, fraction = divmod(ticks, base)
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    if srt:
        return f"{hours:02}:{minutes:02}:{seconds:02},{fraction:03}"
    return f"{hours}:{minutes:02}:{seconds:02}.{fraction:02}"


def wrap(text, limits, japanese):
    if not text:
        return []
    manual = [" ".join(part.split()) for part in text.splitlines()]
    if len(manual) > 1:
        if len(manual) == 2 and all(0 < len(line) <= limit for line, limit in zip(manual, limits)):
            return manual
        raise ValueError("manual line breaks must fit in two lines")
    text = manual[0]
    if len(text) <= limits[0]:
        return [text]
    candidates = []
    for cut in range(1, len(text)):
        left, right = text[:cut].rstrip(), text[cut:].lstrip()
        if not left or not right or len(left) > limits[0] or len(right) > limits[1]:
            continue
        if right[0] in (NO_LINE_START if japanese else "、。，．！？：；）】》」』…"):
            continue
        space = text[cut - 1:cut + 1].strip() != text[cut - 1:cut + 1]
        boundary = space or left[-1] in "、。，！？…"
        if japanese and not boundary and left[-1] not in PARTICLES:
            continue
        candidates.append((not boundary, abs(len(left) - len(right)), cut, left, right))
    if not candidates:
        raise ValueError("no usable break; add a manual newline, move the anchor, or split the cue")
    return list(min(candidates)[-2:])


def ass_color(color):
    return f"&H00{color[5:7]}{color[3:5]}{color[1:3]}"


def translation_size(jp_size, profile):
    return round(jp_size * (0.68 if profile == "phone" else 0.58))


def layout(cues, anchor, profile, number=True):
    x, y = anchor
    if not (0 <= x < RIGHT_EDGE and 0 <= y < BOTTOM_EDGE):
        raise ValueError("anchor must be inside the 1920x1080 layout safe area")
    for index, (start, end, jp, cn, section) in enumerate(cues, 1):
        jp_size = SIZES[profile][section]
        cn_size = translation_size(jp_size, profile)
        jp_step, cn_step = round(jp_size * 1.18), round(cn_size * 1.18)
        jp_width, cn_width = jp_size + TRACKING, cn_size + TRACKING
        try:
            jp_lines = wrap(jp, (min(16, (RIGHT_EDGE - x) // jp_width),
                                 min(16, (RIGHT_EDGE - x - jp_size) // jp_width)), True)
        except ValueError as error:
            raise ValueError(f"cue {index}, JP: {error}") from None
        cn_limit = min(26, (RIGHT_EDGE - x) // cn_width)
        try:
            cn_lines = wrap(cn, (cn_limit, cn_limit), False)
        except ValueError as error:
            raise ValueError(f"cue {index}, CN: {error}") from None

        show_number = number and section == "verse"
        jp_top = y + (38 if show_number else 0)
        cn_top = jp_top + (len(jp_lines) - 1) * jp_step + jp_size + 12
        lines = []
        for role, words, top, step, indent, size in (
            ("JP", jp_lines, jp_top, jp_step, jp_size, jp_size),
            ("CN", cn_lines, cn_top, cn_step, 0, cn_size),
        ):
            for offset, line in enumerate(words):
                left = x + (indent if offset else 0)
                line_top = top + offset * step
                line_width = len(line) * (size + TRACKING) - TRACKING
                lines.append((role, line, left, line_top, line_width, size))
        if max(top + size for _, _, _, top, _, size in lines) > BOTTOM_EDGE:
            raise ValueError(f"cue {index}: subtitle block exceeds the bottom safe margin; move the anchor")
        rule_width = round(lines[0][4] * 0.34) if show_number else 0
        yield start, end, section, rule_width, lines


def build(cues, anchor, palette, profile, number=True):
    x, y = anchor
    styles = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {WIDTH}", f"PlayResY: {HEIGHT}",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    ]
    events = [
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    colors = PALETTES[palette]
    cn_font = "Noto Sans SC" if profile == "phone" else "Noto Serif SC"
    for section, jp_size in SIZES[profile].items():
        for role, font, size in (("JP", "Shippori Mincho", jp_size),
                                 ("CN", cn_font, translation_size(jp_size, profile))):
            color = ass_color(colors[role])
            bold = -1 if role == "CN" and profile == "phone" else 0
            styles.append(f"Style: {role}_{section},{font},{size},{color},{color},&H00000000,&H00000000,{bold},0,0,0,100,100,{TRACKING},0,1,0,0,7,0,0,0,1")
    color = ass_color(colors["NUM"])
    styles.append(f"Style: NUM,Consolas,18,{color},{color},&H00000000,&H00000000,0,0,0,0,100,100,3,0,1,0,0,7,0,0,0,1")

    for index, (start, end, section, rule_width, lines) in enumerate(layout(cues, anchor, profile, number), 1):
        start_ass, end_ass = timestamp(start), timestamp(end)
        fade_in, fade_out = min(200, (end - start) // 4), min(260, (end - start) // 4)
        fade = rf"\fad({fade_in},{fade_out})"

        if rule_width:
            events.append(rf"Dialogue: 0,{start_ass},{end_ass},NUM,,0,0,0,,{{\an7\pos({x},{y}){fade}\p1}}m 0 0 l {rule_width} 0 {rule_width} 1 0 1{{\p0}}")
            events.append(rf"Dialogue: 0,{start_ass},{end_ass},NUM,,0,0,0,,{{\an7\pos({x},{y + 8}){fade}}}{index:02}")

        for role, line, left, top, _, _ in lines:
            line_start = timestamp(start + 120) if role == "CN" and end - start >= 2000 else start_ass
            events.append(rf"Dialogue: 0,{line_start},{end_ass},{role}_{section},,0,0,0,,{{\an7\pos({left},{top}){fade}}}{line.translate(ASS_LITERAL)}")
    return "\n".join(styles + events) + "\n"


def srt_text(cues):
    blocks = []
    for index, (start, end, jp, cn, _) in enumerate(cues, 1):
        bilingual = "\n".join(part for part in (jp, cn) if part)
        blocks.append(f"{index}\n{timestamp(start, True)} --> {timestamp(end, True)}\n{bilingual}")
    return "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cues", type=Path)
    parser.add_argument("-o", "--out", type=Path, required=True)
    parser.add_argument("--srt", type=Path, help="also export plain bilingual SRT")
    parser.add_argument("--place", type=Path, help="placement JSON from sub_place.py")
    parser.add_argument("--anchor", help="override the placement with a top-left X,Y")
    parser.add_argument("--palette", choices=PALETTES, help="override the placement palette")
    parser.add_argument("--profile", choices=SIZES)
    parser.add_argument("--no-number", action="store_true")
    args = parser.parse_args()
    try:
        inputs = [args.cues] + ([args.place] if args.place else [])
        paths = inputs + [args.out] + ([args.srt] if args.srt else [])
        if len({path.resolve() for path in paths}) != len(paths):
            raise ValueError("cues, placement, ASS and SRT paths must be distinct")
        place = json.loads(args.place.read_text(encoding="utf-8-sig")) if args.place else {}
        if not isinstance(place, dict):
            raise ValueError("place must be a placement JSON object")
        if args.anchor:
            x, y = map(int, args.anchor.split(","))
        else:
            point = place.get("anchor", {"x": 150, "y": 124})
            x, y = int(point["x"]), int(point["y"])
            if place and "canvas" not in place and "size" in place:
                w, h = place["size"]
                x, y = round(x * WIDTH / w), round(y * HEIGHT / h)
        palette = args.palette or place.get("color", "light")
        if palette not in PALETTES:
            raise ValueError("place palette must be light or dark")
        cues = read_cues(args.cues)
        profile = args.profile or place.get("profile", "phone")
        if profile not in SIZES:
            raise ValueError("place profile must be phone or desktop")
        ass = build(cues, (x, y), palette, profile, number=not args.no_number and place.get("number", True))
        if args.place and not args.anchor and not args.palette and place.get("passes") is False:
            print("warning: review the estimated contrast in the rendered subtitle area",
                  file=sys.stderr)
        args.out.write_text(ass, encoding="utf-8")
        if args.srt:
            args.srt.write_text(srt_text(cues), encoding="utf-8")
    except (KeyError, OSError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.exit(2, f"sub_build: {error}\n")
    print(f"{len(cues)} cues -> {args.out}")


if __name__ == "__main__":
    main()

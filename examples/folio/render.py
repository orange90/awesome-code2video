"""Render a ten-second fictional launch film offline with Pillow and FFmpeg."""

import argparse
from functools import lru_cache
import json
from pathlib import Path
import subprocess
import time

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H, FPS = 1280, 720, 24
INK, PAPER, MUTED = "#202724", "#F6F4E9", "#A8B2A8"


@lru_cache(maxsize=64)
def font(size):
    return ImageFont.load_default(size=size)


def label(d, xy, text, size, color, bold=False):
    d.text(
        xy,
        text,
        font=font(size),
        fill=color,
        anchor="lt",
        stroke_width=int(bold),
        stroke_fill=color,
    )


def clamp(t):
    return min(1.0, max(0.0, t))


def ease(t):
    return 1 - (1 - clamp(t)) ** 3


def mark(d, x, y, scale, color, shift=0):
    for i in range(3):
        left = int(x + i * scale * 0.26)
        top = int(y + (2 - i) * scale * 0.16 + shift * (i - 1))
        d.rounded_rectangle(
            (left, top, left + int(scale * 0.19), top + int(scale * 0.62)),
            radius=int(scale * 0.07),
            fill=color,
        )


def frame(n, config, screen, boxes):
    t = n / FPS
    intro, end = t < 2, t >= 8
    im = Image.new("RGB", (W, H), INK if intro or end else PAPER)
    d = ImageDraw.Draw(im)
    fg = PAPER if intro or end else INK
    mark(d, 58, 42, 38, fg)
    label(d, (101, 45), "Folio", 28, fg, True)
    label(d, (954, 52), "PRODUCT NOTES     /     VOL. 01", 17, fg)
    d.line((58, 106, 1222, 106), fill="#667168", width=1)
    if intro or end:
        u = t if intro else t - 8
        dy = round(29 * (1 - ease(u / 0.6)))
        color = "#D8ED89"
        if intro:
            label(d, (60, 163), "FIELD GUIDE    /    001", 21, color)
            label(d, (56, 240 + dy), "A little more", 94, fg, True)
            label(d, (56, 345 + dy), "perspective.", 94, fg, True)
            label(d, (62, 507), "A new way to see the work ahead.", 27, MUTED)
        else:
            label(d, (60, 163), "FOLIO    /    WORKSPACE EDITION", 21, color)
            label(d, (56, 240 + dy), "Same work.", 94, fg, True)
            label(d, (56, 345 + dy), "New angle.", 94, fg, True)
            label(d, (62, 507), "Explore views in your workspace.", 27, MUTED)
        for i in range(5):
            a = ease((u - 0.07 * i) / 0.8)
            x = 805 + i * 67
            y = int(228 + (4 - i) * 31 + (1 - a) * 90)
            d.rounded_rectangle(
                (x, y, x + 56, y + 197),
                18,
                fill=["#405245", "#61775C", "#91A769", "#B4CD7F", color][i],
            )
    else:
        u = t - 2
        accent = config["accent"]
        d.rounded_rectangle((56, 146, 277, 182), 17, fill=accent)
        label(d, (75, 155), "FEATURE   /   01", 18, INK, True)
        label(d, (55, 239), "Meet the", 61, INK, True)
        words = config["feature"].split()
        for j, word in enumerate(words):
            label(
                d,
                (54, 309 + j * 73),
                word + ("." if j == len(words) - 1 else ""),
                72,
                INK,
                True,
            )
        d.line((60, 506, 388, 506), fill="#B7BCAE")
        label(d, (60, 531), "One team. Six tasks.", 23, INK)
        label(d, (60, 566), "Choose your view.", 21, "#56665C")
        x = 451 + int((1 - ease(u / 0.7)) * 95)
        y = 145 + int((1 - ease(u / 0.7)) * 32)
        d.rounded_rectangle((x + 7, y + 10, x + 774, y + 474), 22, fill="#CDD3C5")
        d.rounded_rectangle((x, y, x + 767, y + 464), 22, fill=accent)
        im.paste(screen, (x + 12, y + 12))
        for box, begin in zip(boxes, (1.25, 3.65)):
            progress = clamp((u - begin) / 0.5)
            if 0 < progress and u < begin + 1.85:
                left, top, right, bottom = box
                left += x + 12
                right += x + 12
                top += y + 12
                bottom += y + 12
                width = round((right - left) * ease(progress))
                d.rounded_rectangle(
                    (left, top, left + width, bottom), 6, outline="#345446", width=3
                )
                px = right - 10 + round(32 * (1 - ease(progress)))
                py = bottom - 6 + round(24 * (1 - ease(progress)))
                d.polygon(
                    [
                        (px, py),
                        (px + 4, py + 23),
                        (px + 11, py + 15),
                        (px + 24, py + 14),
                    ],
                    fill=INK,
                    outline="white",
                )
        # A short underline draws attention to the active view selector.
        w = round(104 * ease((u - 0.5) / 0.65))
        if w:
            d.rounded_rectangle((x + 41, y + 85, x + 41 + w, y + 89), 2, fill=accent)
    d.line((58, 635, 1222, 635), fill="#667168")
    label(d, (60, 658), "FOLIO STUDIO     /     MOTION SERIES", 17, fg)
    label(
        d,
        (1043, 658),
        ("01" if intro else "03" if end else "02") + "    /    03",
        19,
        fg,
    )
    return im


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text())
    if len(cfg["feature"].split()) != 2:
        parser.error("Use a short two-word feature name.")
    with Image.open(args.config.parent / cfg["screen"]) as source:
        boxes = json.loads(source.info.get("focus_boxes", "[]"))
        screen = source.convert("RGB").resize((744, 440), Image.Resampling.LANCZOS)
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{W}x{H}",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-qp",
        "19",
        "-g",
        str(FPS),
        "-bf",
        "0",
        "-sc_threshold",
        "0",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(args.output),
    ]
    start = time.perf_counter()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for n in range(10 * FPS):
            enc.stdin.write(frame(n, cfg, screen, boxes).tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("FFmpeg failed")
    print(
        f"{args.output.name}: {10 * FPS} frames, {time.perf_counter() - start:.2f} s wall time"
    )


if __name__ == "__main__":
    main()

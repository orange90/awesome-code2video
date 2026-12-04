"""Draw two original screenshots of the fictional Folio app from the same task list."""

import json
from PIL import Image, ImageDraw, PngImagePlugin
from render import ROOT, INK, label, mark

tasks = [
    "Write brief",
    "Gather ideas",
    "Map flow",
    "Cut teaser",
    "Review copy",
    "Ship update",
]
if __name__ == "__main__":
    for board in (True, False):
        im = Image.new("RGB", (744, 440), "#FEFFF9")
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 744, 40), fill=INK)
        mark(d, 17, 9, 22, "#DAEB96")
        label(d, (45, 11), "Folio   /   Studio", 16, "#F8FAF3", True)
        label(d, (617, 13), "WORKSPACE", 13, "#CFD4CB")
        label(d, (27, 55), "Board view" if board else "Week view", 23, INK, True)
        label(d, (522, 60), "PROJECT  /  LAUNCH", 15, "#5D6B63")
        d.line((27, 94, 717, 94), fill="#CFD5C8")
        if board:
            for j, name in enumerate(["QUEUED", "IN PROGRESS", "REVIEW"]):
                x = 26 + j * 234
                d.rounded_rectangle((x, 111, x + 220, 405), 10, fill="#EAF0E7")
                label(d, (x + 14, 130), name, 15, "#43534B", True)
                for k in range(2):
                    y = 172 + k * 100
                    d.rounded_rectangle(
                        (x + 12, y, x + 207, y + 84), 9, fill="white", outline="#D1D9CE"
                    )
                    label(d, (x + 23, y + 15), tasks[j * 2 + k], 20, INK, True)
                    d.rounded_rectangle(
                        (x + 23, y + 49, x + 72, y + 66), 7, fill="#D5E6D8"
                    )
                    label(
                        d, (x + 88, y + 49), "F-%02d" % (1 + j * 2 + k), 14, "#64726A"
                    )
        else:
            for j, name in enumerate(
                ["MON 12", "TUE 13", "WED 14", "THU 15", "FRI 16"]
            ):
                x = 26 + j * 139
                d.rounded_rectangle((x, 111, x + 132, 405), 9, fill="#F3EFE5")
                label(d, (x + 9, 128), name, 15, "#625944", True)
                for h in range(1, 5):
                    d.line((x + 4, 151 + h * 47, x + 128, 151 + h * 47), fill="#DDD9D0")
            for i, (day, slot) in enumerate(
                [(0, 0), (0, 3), (1, 1), (2, 2), (3, 1), (4, 3)]
            ):
                x = 29 + day * 139
                y = 165 + slot * 53
                d.rounded_rectangle(
                    (x, y, x + 125, y + 47), 6, fill="#FFE0AF", outline="#E5BD86"
                )
                label(d, (x + 6, y + 7), tasks[i], 15, INK, True)
                label(d, (x + 6, y + 28), "F-%02d" % (i + 1), 12, "#685F4C")
        meta = PngImagePlugin.PngInfo()
        boxes = (
            [(272, 172, 467, 256), (506, 272, 701, 356)]
            if board
            else [(168, 218, 293, 265), (585, 324, 710, 371)]
        )
        meta.add_text("focus_boxes", json.dumps(boxes))
        im.save(ROOT / "screens" / ("board.png" if board else "week.png"), pnginfo=meta)

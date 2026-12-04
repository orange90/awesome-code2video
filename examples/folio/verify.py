"""Check the published cut lengths and identify changed intervals after decoding."""

from itertools import groupby
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def frames(file):
    info = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(file)]
        )
    )
    (stream,) = info["streams"]
    assert (
        stream["codec_name"],
        stream["width"],
        stream["height"],
        stream["r_frame_rate"],
        stream["nb_frames"],
    ) == ("h264", 1280, 720, "24/1", "240")
    lines = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(file),
            "-map",
            "0:v:0",
            "-f",
            "framemd5",
            "-",
        ],
        text=True,
    )
    return [
        line.split(",")[-1].strip()
        for line in lines.splitlines()
        if line and not line.startswith("#")
    ]


if __name__ == "__main__":
    before, after = [frames(ROOT / f"{name}.mp4") for name in ("before", "after")]
    assert len(before) == len(after) == 240
    runs = [
        (equal, len(list(g)))
        for equal, g in groupby(a == b for a, b in zip(before, after))
    ]
    print("Decoded frame runs (equal, frames):", runs)
    if runs != [(True, 48), (False, 144), (True, 48)]:
        raise SystemExit(
            "The two shipped edits should differ only inside the feature shot."
        )

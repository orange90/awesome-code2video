"""Build the side-by-side cover and loop from the two published MP4s."""

import subprocess
from PIL import Image
from render import ROOT

if __name__ == "__main__":
    w, h, count = 1120, 315, 100
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        str(ROOT / "before.mp4"),
        "-i",
        str(ROOT / "after.mp4"),
        "-filter_complex",
        "[0:v]fps=10,scale=560:315[l];[1:v]fps=10,scale=560:315[r];[l][r]hstack",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    raw = subprocess.check_output(cmd)
    stride = w * h * 3
    assert len(raw) == count * stride
    frames = [
        Image.frombytes("RGB", (w, h), raw[i : i + stride])
        for i in range(0, len(raw), stride)
    ]
    frames[40].save(ROOT / "comparison.png")
    frames[0].save(
        ROOT / "comparison.webp",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        quality=80,
        method=4,
    )

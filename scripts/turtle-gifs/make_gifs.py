"""Build looping GIFs of the cs-1/07-turtle demos into assets/turtle-<name>.gif.

usage: python3 scripts/turtle-gifs/make_gifs.py [DEMO ...]
  DEMO is a file name in cs-1/07-turtle without .py, e.g. fractal.
  With no arguments, rebuilds every turtle-<name>.gif the readme uses.

Needs: python3 with Pillow (runs this script), python3.14 (runs the demos,
for turtle.teleport), ghostscript, and a display (a turtle window opens briefly).
"""

import glob
import math
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DEMOS_DIR = os.path.join(ROOT, "cs-1", "07-turtle")
OUT_DIR = os.path.join(ROOT, "assets")

if sys.argv[1:]:
    DEMOS = sys.argv[1:]
else:
    with open(os.path.join(DEMOS_DIR, "readme.md")) as f:
        DEMOS = re.findall(r"/assets/turtle-([\w-]+)\.gif", f.read())

FPS = 25
HOLD_MS = 2500
PAD = 30


def run(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def build(name, work):
    demo = os.path.join(DEMOS_DIR, name + ".py")

    count = int(
        run("python3.14", os.path.join(HERE, "capture.py"), demo, work, "0").split()[-1]
    )
    duration = min(max(count / 50, 2.5), 7.0)
    stride = max(1, math.ceil(count / (duration * FPS)))
    run("python3.14", os.path.join(HERE, "capture.py"), demo, work, str(stride))

    eps = sorted(glob.glob(os.path.join(work, "*.eps")))
    run(
        "gs",
        "-q",
        "-dSAFER",
        "-dBATCH",
        "-dNOPAUSE",
        "-dEPSCrop",
        "-sDEVICE=png16m",
        "-r144",
        "-dGraphicsAlphaBits=1",
        "-dTextAlphaBits=1",
        "-sOutputFile=" + os.path.join(work, "%05d.png"),
        *eps,
    )
    frames = [
        Image.open(p).convert("RGB")
        for p in sorted(glob.glob(os.path.join(work, "*.png")))
    ]

    # one crop box that fits every frame (turtle cursor included)
    box = None
    for f in frames:
        b = ImageOps.invert(f).getbbox()
        if b:
            box = (
                b
                if box is None
                else (
                    min(box[0], b[0]),
                    min(box[1], b[1]),
                    max(box[2], b[2]),
                    max(box[3], b[3]),
                )
            )
    w, h = frames[0].size
    box = (
        max(box[0] - PAD, 0),
        max(box[1] - PAD, 0),
        min(box[2] + PAD, w),
        min(box[3] + PAD, h),
    )
    frames = [f.crop(box) for f in frames]

    # shared palette taken from the final frame plus a mid frame (cursor colors)
    sample = Image.new("RGB", (frames[0].width * 2, frames[0].height))
    sample.paste(frames[-1], (0, 0))
    sample.paste(frames[len(frames) // 2], (frames[0].width, 0))
    pal = sample.quantize(colors=64, dither=Image.Dither.NONE)
    frames = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]

    delay = max(20, round(duration * 1000 / len(frames) / 10) * 10)
    durations = [delay] * (len(frames) - 1) + [HOLD_MS]
    out = os.path.join(OUT_DIR, f"turtle-{name}.gif")
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=1,
    )
    print(
        f"{name}: {count} updates, stride {stride}, {len(frames)} frames @ {delay}ms, "
        f"{frames[0].size[0]}x{frames[0].size[1]}, {os.path.getsize(out) // 1024} KB"
    )


for name in DEMOS:
    with tempfile.TemporaryDirectory() as work:
        build(name, work)

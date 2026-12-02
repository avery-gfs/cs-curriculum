"""Run a turtle demo and dump canvas frames as EPS (called by make_gifs.py).

usage: python3.14 capture.py DEMO.py OUTDIR STRIDE
  STRIDE 0 = count screen updates only (prints the count).
"""

import os
import random
import runpy
import sys
import turtle

demo, outdir, stride = sys.argv[1], sys.argv[2], int(sys.argv[3])
random.seed(7)  # same random walk in count and capture passes

screen = turtle.Screen()
screen.setup(800, 800)
canvas = screen.getcanvas()

state = {"n": 0, "frame": 0}
orig_update = turtle.TurtleScreen._update


def snap():
    path = os.path.join(outdir, f"{state['frame']:05d}.eps")
    canvas.postscript(
        file=path, colormode="color", x=-400, y=-400, width=800, height=800
    )
    state["frame"] += 1


def patched_update(self):
    orig_update(self)
    state["n"] += 1
    if stride and state["n"] % stride == 0:
        snap()


turtle.TurtleScreen._update = patched_update
turtle.TurtleScreen.delay = lambda self, d=None: 0  # draw as fast as possible
screen._delayvalue = 0


def finish(*a, **k):
    screen.update()
    if stride:
        snap()  # final frame, turtle hidden
    else:
        print(state["n"])
    raise SystemExit(0)


turtle.done = finish
turtle.mainloop = finish

runpy.run_path(demo, run_name="__main__")
finish()

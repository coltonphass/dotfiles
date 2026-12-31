#!/usr/bin/env python3
"""Save one flag as a picture:  png.py CREW OUT.png [PIXEL_SIZE] [MARGIN] [BACKGROUND, e.g. 181825]"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from draw import COLORS, CREWS, grid
crew, out, size, margin, back = (sys.argv[1:] + ["", "", "12", "0", ""][len(sys.argv) - 1:])[:5]
if crew not in CREWS or not out:
    sys.exit(f"{__doc__}\nCrews: {', '.join(CREWS)}")
rows, m = grid(crew), int(margin)
side = len(rows) + 2 * m
solid = bytes.fromhex(back) + b"\xff" if back else b"\0\0\0\0"
data = b"".join(solid if not (0 <= x < 22 and 0 <= y < 22) or rows[y][x] == "." else bytes.fromhex(COLORS[rows[y][x]]) + b"\xff"
                for y in range(-m, 22 + m) for x in range(-m, 22 + m))
subprocess.run(["magick", "-size", f"{side}x{side}", "-depth", "8", "rgba:-", "-filter", "point", "-resize", f"{side * int(size)}x", f"PNG32:{out}"], input=data, check=True)

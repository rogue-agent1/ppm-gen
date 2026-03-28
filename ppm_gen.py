#!/usr/bin/env python3
"""ppm_gen - Generate PPM (Portable Pixmap) images."""
import argparse, math, sys

def mandelbrot(w, h, max_iter=100):
    pixels = []
    for py in range(h):
        row = []
        for px in range(w):
            x0 = (px / w) * 3.5 - 2.5
            y0 = (py / h) * 2.0 - 1.0
            x, y, i = 0.0, 0.0, 0
            while x*x + y*y <= 4 and i < max_iter:
                x, y = x*x - y*y + x0, 2*x*y + y0
                i += 1
            if i == max_iter: row.append((0,0,0))
            else:
                t = i / max_iter
                r = int(9*(1-t)*t*t*t*255)
                g = int(15*(1-t)*(1-t)*t*t*255)
                b = int(8.5*(1-t)*(1-t)*(1-t)*t*255)
                row.append((r,g,b))
        pixels.append(row)
    return pixels

def julia(w, h, cr=-0.7, ci=0.27015, max_iter=100):
    pixels = []
    for py in range(h):
        row = []
        for px in range(w):
            x = (px / w) * 3.0 - 1.5
            y = (py / h) * 3.0 - 1.5
            i = 0
            while x*x + y*y <= 4 and i < max_iter:
                x, y = x*x - y*y + cr, 2*x*y + ci
                i += 1
            t = i / max_iter
            row.append((int(t*255), int(t*128), int((1-t)*255)))
        pixels.append(row)
    return pixels

def write_ppm(path, pixels, w, h):
    with open(path, "w") as f:
        f.write(f"P3\n{w} {h}\n255\n")
        for row in pixels:
            for r,g,b in row: f.write(f"{r} {g} {b} ")
            f.write("\n")

def main():
    p = argparse.ArgumentParser(description="Generate PPM images")
    p.add_argument("pattern", choices=["mandelbrot","julia"])
    p.add_argument("-W","--width", type=int, default=320)
    p.add_argument("-H","--height", type=int, default=240)
    p.add_argument("-o","--output", default="out.ppm")
    a = p.parse_args()
    gen = {"mandelbrot":mandelbrot,"julia":julia}[a.pattern]
    pixels = gen(a.width, a.height)
    write_ppm(a.output, pixels, a.width, a.height)
    print(f"Wrote {a.output}: {a.width}x{a.height} {a.pattern}")

if __name__ == "__main__": main()

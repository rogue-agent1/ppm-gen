#!/usr/bin/env python3
"""PPM image generator — create images without any libraries."""
import sys, math

def write_ppm(filename, pixels, w, h):
    with open(filename, 'wb') as f:
        f.write(f'P6\n{w} {h}\n255\n'.encode())
        for y in range(h):
            for x in range(w):
                r, g, b = pixels[y][x]
                f.write(bytes([r, g, b]))

def gradient(w=256, h=256):
    return [[(x, y, 128) for x in range(w)] for y in range(h)]

def plasma(w=256, h=256):
    pixels = []
    for y in range(h):
        row = []
        for x in range(w):
            v = math.sin(x/16) + math.sin(y/16) + math.sin((x+y)/16) + math.sin(math.sqrt(x*x+y*y)/8)
            r = int((math.sin(v * math.pi) + 1) * 127)
            g = int((math.sin(v * math.pi + 2) + 1) * 127)
            b = int((math.sin(v * math.pi + 4) + 1) * 127)
            row.append((r, g, b))
        pixels.append(row)
    return pixels

def checkerboard(w=256, h=256, sq=32):
    return [[((200,200,200) if ((x//sq)+(y//sq))%2==0 else (50,50,50)) for x in range(w)] for y in range(h)]

def mandelbrot_img(w=256, h=256, max_iter=50):
    pixels = []
    for y in range(h):
        row = []
        for x in range(w):
            x0 = (x/w)*3.5 - 2.5; y0 = (y/h)*2 - 1
            zx, zy, i = 0, 0, 0
            while zx*zx+zy*zy < 4 and i < max_iter:
                zx, zy = zx*zx-zy*zy+x0, 2*zx*zy+y0; i += 1
            t = i / max_iter
            row.append((int(9*(1-t)*t*t*t*255), int(15*(1-t)*(1-t)*t*t*255), int(8.5*(1-t)*(1-t)*(1-t)*t*255)))
        pixels.append(row)
    return pixels

GENS = {'gradient': gradient, 'plasma': plasma, 'checkerboard': checkerboard, 'mandelbrot': mandelbrot_img}

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('pattern', choices=list(GENS.keys()), default='plasma', nargs='?')
    p.add_argument('-o', '--output', default='output.ppm')
    p.add_argument('-W', '--width', type=int, default=256)
    p.add_argument('-H', '--height', type=int, default=256)
    args = p.parse_args()
    pixels = GENS[args.pattern](args.width, args.height)
    write_ppm(args.output, pixels, args.width, args.height)
    print(f"Wrote {args.output} ({args.width}x{args.height})")

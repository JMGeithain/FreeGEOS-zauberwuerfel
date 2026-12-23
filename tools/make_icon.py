#!/usr/bin/env python3
"""Programmsymbol von Zauberwuerfel: ein Wuerfel, dessen obere Ebene sich
gerade dreht, auf durchsichtigem Grund in den 16 GEOS-Farben. Erzeugt
Zauberwuerfel/zicon.goh (gross 64x40, normal 48x30, klein 32x20, Werkzeug
15x15), icon/zauberwuerfel-64x40.pcx zum Nachbearbeiten im Icon-Editor und
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import math, os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
W, Y, R, G, B, O = 15, 14, 12, 2, 9, 6
TOP   = [[W, Y, W], [B, W, R], [W, G, W]]
FRONT = [[G, R, Y], [G, G, B], [W, G, G]]   # von oben nach unten
RIGHT = [[R, B, R], [Y, R, G], [R, R, O]]


def cube(w, h, n, turn, r, gap, cy):
    """n Steine je Kante; die oberste Ebene ist um turn Grad gedreht"""
    im = Image.new('P', (w, h), T)
    d = ImageDraw.Draw(im)
    yaw, pit = math.radians(-38), math.radians(30)

    def pr(x, y, z, a):
        a = yaw + math.radians(a)
        x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
        return (w / 2 + r * x, cy - r * (y * math.cos(pit) - z * math.sin(pit)))

    def poly(p, f):
        d.polygon([(round(x), round(y)) for x, y in p], fill=f)

    def slab(y0, y1, a, rows, top):
        c = lambda i: -1 + 2 * i / n
        for ax, tab in (((1, 0), FRONT), ((0, 1), RIGHT), ((-1, 0), None), ((0, -1), None)):
            # Seite: Punkt P(t, y), t laeuft von links nach rechts
            def P(t, y, ax=ax):
                return pr(*((t, y, 1) if ax == (1, 0) else (1, y, -t) if ax == (0, 1) else
                            (-t, y, -1) if ax == (-1, 0) else (-1, y, t)), a)
            if P(1, 0)[0] <= P(-1, 0)[0]:
                continue
            poly([P(-1, y0), P(1, y0), P(1, y1), P(-1, y1)], 0)
            for row in rows:
                for i in range(n):
                    b0, b1 = 1 - 2 * (row + 1) / n + gap, 1 - 2 * row / n - gap
                    poly([P(c(i) + gap, b0), P(c(i + 1) - gap, b0), P(c(i + 1) - gap, b1), P(c(i) + gap, b1)],
                         (tab or FRONT)[row][i])
        poly([pr(-1, y1, 1, a), pr(1, y1, 1, a), pr(1, y1, -1, a), pr(-1, y1, -1, a)], 0 if top else 8)
        if top:
            for i in range(n):
                for j in range(n):
                    poly([pr(x, y1, z, a) for x, z in ((c(i) + gap, c(j) + gap), (c(i + 1) - gap, c(j) + gap),
                          (c(i + 1) - gap, c(j + 1) - gap), (c(i) + gap, c(j + 1) - gap))], TOP[j][i])

    cut = 1 - 2 / n
    slab(-1, cut, 0, range(1, n), False)
    slab(cut, 1, turn, [0], True)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    w, h = im.size
    out = []
    for y in range(h):
        row = [im.getpixel((x, y)) for x in range(w)]
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, w, 2)]
    return out


SIZES = [('ZLargeIconMoniker', 'large', 'icon', cube(64, 40, 3, 28, 14.2, .07, 20)),
         ('ZSmallIconMoniker', 'standard', 'icon', cube(48, 30, 3, 28, 10.6, .1, 15)),
         ('ZTinyIconMoniker', 'tiny', 'icon', cube(32, 20, 2, 0, 7.4, .12, 9.6)),
         ('ZMiniIconMoniker', 'tiny', 'tool', cube(15, 15, 2, 0, 5.2, .16, 7))]
txt = '/* Erzeugt von tools/make_icon.py - Zauberwuerfel, oberste Ebene gedreht */\n\n'
for name, size, style, im in SIZES:
    dat, (w, h) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, w, h, len(dat) + 6, w, h))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'Zauberwuerfel', 'zicon.goh'), 'w').write(txt)

icon = os.path.join(here, '..', 'icon')
os.makedirs(icon, exist_ok=True)
big = SIZES[0][3]
pcx = Image.new('P', big.size)
pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
pcx.putdata([7 if v == T else v for v in big.getdata()])
pcx.save(os.path.join(icon, 'zauberwuerfel-64x40.pcx'))
prev = Image.new('RGB', (690, 180), (170, 170, 170))
x = 10
for _, _, _, im in SIZES:
    o = Image.new('RGB', im.size)
    o.putdata([GEOS[7] if v == T else GEOS[v] for v in im.getdata()])
    prev.paste(o.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, 10))
    x += im.width * 4 + 15
prev.save(os.path.join(icon, 'vorschau.png'))

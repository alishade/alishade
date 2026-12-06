"""Genera los recursos pixel art del README de Alishade."""
import os, random
from PIL import Image, ImageDraw

OUT = "/Users/alishaibarra/Documents/alishade/assets/pixel"
os.makedirs(OUT, exist_ok=True)

BG, BG2 = "#1A1412", "#2A1E1A"
COPPER, BROWN, CREAM, DARK = "#C08A6A", "#5C3A2E", "#F3E3D3", "#0E0A09"
RAMP = ["#F3E3D3", "#EBCDB5", "#DDB295", "#D09C7E", "#C08A6A", "#A8714F", "#8E5A3E"]

G = {
"A":".###.|#...#|#...#|#####|#...#|#...#|#...#",
"B":"####.|#...#|#...#|####.|#...#|#...#|####.",
"C":".###.|#...#|#....|#....|#....|#...#|.###.",
"D":"####.|#...#|#...#|#...#|#...#|#...#|####.",
"E":"#####|#....|#....|####.|#....|#....|#####",
"F":"#####|#....|#....|####.|#....|#....|#....",
"G":".###.|#...#|#....|#.###|#...#|#...#|.###.",
"H":"#...#|#...#|#...#|#####|#...#|#...#|#...#",
"I":".###.|..#..|..#..|..#..|..#..|..#..|.###.",
"J":"..###|...#.|...#.|...#.|...#.|#..#.|.##..",
"K":"#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#",
"L":"#....|#....|#....|#....|#....|#....|#####",
"M":"#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#",
"N":"#...#|#...#|##..#|#.#.#|#..##|#...#|#...#",
"O":".###.|#...#|#...#|#...#|#...#|#...#|.###.",
"P":"####.|#...#|#...#|####.|#....|#....|#....",
"Q":".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#",
"R":"####.|#...#|#...#|####.|#.#..|#..#.|#...#",
"S":".####|#....|#....|.###.|....#|....#|####.",
"T":"#####|..#..|..#..|..#..|..#..|..#..|..#..",
"U":"#...#|#...#|#...#|#...#|#...#|#...#|.###.",
"V":"#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
"W":"#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.",
"X":"#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
"Y":"#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
"Z":"#####|....#|...#.|..#..|.#...|#....|#####",
"0":".###.|#...#|#..##|#.#.#|##..#|#...#|.###.",
"1":"..#..|.##..|..#..|..#..|..#..|..#..|.###.",
"2":".###.|#...#|....#|...#.|..#..|.#...|#####",
" ":".....|.....|.....|.....|.....|.....|.....",
".":".|.|.|.|.|.|#",
"·":".|.|.|#|.|.|.",
"!":"#|#|#|#|#|.|#",
"?":".###.|#...#|....#|...#.|..#..|.....|..#..",
":":".|#|.|.|.|#|.",
">":"#...|##..|###.|####|###.|##..|#...",
}
ACC = {"Á":("A","...#.|..#.."),"É":("E","...#.|..#.."),"Í":("I","...#.|..#.."),
       "Ó":("O","...#.|..#.."),"Ú":("U","...#.|..#.."),"Ñ":("N",".##.#|#..#.")}

def glyph(ch):
    """Devuelve 9 filas: 2 de acento + 7 de letra."""
    if ch in ACC:
        base, acc = ACC[ch]
        return acc.split("|") + G[base].split("|")
    rows = G[ch].split("|")
    return ["." * len(rows[0])] * 2 + rows

def text_pixels(text, gap=1):
    px, x = [], 0
    for ch in text.upper():
        rows = glyph(ch)
        for y, row in enumerate(rows):
            for i, c in enumerate(row):
                if c == "#":
                    px.append((x + i, y))
        x += len(rows[0]) + gap
    return px, x - gap

def rects(px, s, ox, oy, fill=None, ramp=None):
    out = []
    for x, y in px:
        f = ramp[min(max(y - 2, 0), len(ramp) - 1)] if ramp else fill
        out.append(f'<rect x="{ox + x*s}" y="{oy + y*s}" width="{s}" height="{s}" fill="{f}"/>')
    return "".join(out)

def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{body}</svg>')

def pixel_frame(w, h, p, fill, border, inner=None):
    """Caja con esquinas escalonadas al estilo 8 bits."""
    b = [f'<rect x="{p}" y="0" width="{w-2*p}" height="{h}" fill="{border}"/>',
         f'<rect x="0" y="{p}" width="{w}" height="{h-2*p}" fill="{border}"/>',
         f'<rect x="{2*p}" y="{p}" width="{w-4*p}" height="{h-2*p}" fill="{fill}"/>',
         f'<rect x="{p}" y="{2*p}" width="{w-2*p}" height="{h-4*p}" fill="{fill}"/>']
    if inner:
        b.append(f'<rect x="{2*p}" y="{2*p}" width="{w-4*p}" height="{p}" fill="{inner}"/>')
    return "".join(b)

random.seed(7)

# ---------- Banner ----------
W, H = 880, 260
body = [pixel_frame(W, H, 8, BG, BROWN)]
# estrellas que parpadean
for i in range(46):
    while True:
        x, y = random.randrange(24, W - 24, 4), random.randrange(20, H - 50, 4)
        if not (150 < x < 730 and 16 < y < 205):
            break
    s = random.choice([4, 4, 4, 8])
    col = random.choice([CREAM, COPPER, "#8E5A3E"])
    dur = random.choice([1.6, 2.2, 3.0, 3.8])
    body.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}">'
                f'<animate attributeName="opacity" values="1;0.15;1" dur="{dur}s" '
                f'begin="{random.random()*3:.1f}s" repeatCount="indefinite"/></rect>')
# nombre
px, tw = text_pixels("ALISHADE")
s = 10
ox, oy = (W - tw * s) // 2, 22
body.append(rects(px, s, ox + s, oy + s, fill=DARK))        # sombra
body.append(rects(px, s, ox, oy, ramp=RAMP))
# subtítulo
px, tw = text_pixels("CÓDIGO · DISEÑO · EDUCACIÓN")
s = 4
body.append(rects(px, s, (W - tw * s) // 2, 128, fill=COPPER))
# press start
px, tw = text_pixels("> PRESS START")
s = 3
body.append(f'<g>{rects(px, s, (W - tw*s)//2, 176, fill=CREAM)}'
            '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
            'dur="1.2s" repeatCount="indefinite"/></g>')
# suelo de baldosas
for i, x in enumerate(range(16, W - 16, 16)):
    body.append(f'<rect x="{x}" y="{H-36}" width="16" height="8" fill="{COPPER if i%2 else BROWN}"/>')
    body.append(f'<rect x="{x}" y="{H-28}" width="16" height="12" fill="{BROWN if i%2 else "#3D2620"}"/>')
open(f"{OUT}/banner.svg", "w").write(svg(W, H, "".join(body)))

# ---------- Títulos de sección ----------
def title(name, text, icon):
    s, pad = 4, 16
    px, tw = text_pixels(text)
    ipx = [(x, y + 2) for y, r in enumerate(icon.split("|")) for x, c in enumerate(r) if c == "#"]
    iw = len(icon.split("|")[0])
    w = pad * 2 + (iw + 3 + tw) * s
    h = pad * 2 + 9 * s - 8
    b = [pixel_frame(w, h, 4, BG, COPPER, inner=BG2)]
    b.append(rects(ipx, s, pad, pad - 8, fill=COPPER))
    b.append(rects(px, s, pad + (iw + 3) * s + s // 2, pad - 8 + s // 2, fill=DARK))
    b.append(rects(px, s, pad + (iw + 3) * s, pad - 8, fill=CREAM))
    open(f"{OUT}/{name}.svg", "w").write(svg(w, h, "".join(b)))

HEART = ".#.#.|#####|#####|.###.|..#..|.....|....."
STAR  = "..#..|..#..|#####|.###.|.#.#.|#...#|....."
SWORD = "....#|...#.|#.#..|.#...|#.#..|.....|....."
CHEST = ".###.|#####|#.#.#|#####|#####|.....|....."
MAP   = "#####|#.#.#|#####|#.#.#|#####|.....|....."
MAIL  = "#####|##.##|#.#.#|#...#|#####|.....|....."
title("t-jugadora", "JUGADORA 1", HEART)
title("t-habilidades", "HABILIDADES", STAR)
title("t-inventario", "INVENTARIO", CHEST)
title("t-misiones", "MISIONES", MAP)
title("t-conectemos", "CONECTEMOS", MAIL)

# ---------- Divisor de corazones ----------
W, H, s = 880, 28, 4
b, hx = [], 0
hp = [(x, y) for y, r in enumerate(HEART.split("|")) for x, c in enumerate(r) if c == "#"]
n = W // (8 * s)
for i in range(n):
    col = COPPER if i % 3 else CREAM
    b.append(rects(hp, s, i * 8 * s + 6, 2, fill=col))
open(f"{OUT}/divider.svg", "w").write(svg(W, H, "".join(b)))

# ---------- Pie ----------
W, H = 880, 120
b = [pixel_frame(W, H, 8, BG, BROWN)]
px, tw = text_pixels("SIEMPRE APRENDIENDO · SIEMPRE CREANDO")
s = 3
b.append(rects(px, s, (W - tw*s)//2 + s, 26 + s, fill=DARK))
b.append(rects(px, s, (W - tw*s)//2, 26, ramp=RAMP))
px, tw = text_pixels("CONTINUE? > SÍ")
s = 3
b.append(f'<g>{rects(px, s, (W - tw*s)//2, 66, fill=COPPER)}'
         '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
         'dur="1.2s" repeatCount="indefinite"/></g>')
open(f"{OUT}/footer.svg", "w").write(svg(W, H, "".join(b)))

# ---------- Foto pixelada ----------
src = Image.open("/Users/alishaibarra/Documents/alishade/assets/alisha.jpg").convert("RGB")
from PIL import ImageEnhance, ImageFilter
src = ImageEnhance.Brightness(src).enhance(1.12)
src = ImageEnhance.Contrast(src).enhance(1.15)
src = src.filter(ImageFilter.UnsharpMask(radius=3, percent=120, threshold=2))
small = src.resize((128, 170), Image.LANCZOS)
small = small.quantize(colors=40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
S = 3
big = small.resize((128 * S, 170 * S), Image.NEAREST)
F = 4  # grosor de píxel del marco
fw, fh = big.width + F * 6, big.height + F * 6
frame = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
d = ImageDraw.Draw(frame)
def box(c, inset):
    i = inset
    d.rectangle([i + F, i, fw - 1 - i - F, fh - 1 - i], fill=c)
    d.rectangle([i, i + F, fw - 1 - i, fh - 1 - i - F], fill=c)
box(BROWN, 0)
box(COPPER, F)
box(DARK, F * 2)
frame.paste(big, (F * 3, F * 3))
frame.save(f"{OUT}/alisha-pixel.png", optimize=True)
print("ok", os.listdir(OUT))

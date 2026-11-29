"""Carrusel «La paga extra no es dinero extra» (miércoles 2 dic 2026). 7 diapositivas 1080x1350 (4:5).
Uso: python3 carrusel.py  -> slide_1.png … slide_7.png
Fotos (Pexels): 259251 (Pixabay), 6210765 (Tim Douglas), 6963004, 6963000, 6963014 (Mikhail Nilov; misma chica en 4, 5 y 6).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
INT = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def P(s): return ImageFont.truetype(POP, s)
def I(w, s): return ImageFont.truetype(INT % w, s)
WHITE = (255, 255, 255); PURPLE = (196, 140, 255); PURP_D = (110, 60, 210); INK = (25, 18, 50)
NIGHT = (14, 9, 32); GREY = (120, 115, 140); PINK = (236, 72, 153); SOFT = (225, 215, 250)
LOGO = Image.open(os.path.join(HERE, "..", "..", "cabeceras", "logo_hq.png")).convert("RGBA")
N = 7

def brand_bg():
    bg = Image.new("RGB", (W, H), NIGHT); glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse((90, 220, 990, 1120), fill=(70, 35, 140))
    return ImageChops.add(bg, glow.filter(ImageFilter.GaussianBlur(230)))

def photo(name, cx=0.5, cy=0.5, zoom=1.0):
    im = Image.open(os.path.join(HERE, "fotos", f"pexels_{name}.jpg")).convert("RGB")
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0 = int(min(max(cx * im.width - W / 2, 0), im.width - W)); y0 = int(min(max(cy * im.height - H / 2, 0), im.height - H))
    return im.crop((x0, y0, x0 + W, y0 + H))

def grad(im, top=True, h=600, a=230):
    g = Image.new("L", (1, h))
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.35))
    g = g.resize((W, h)); dark = Image.new("RGB", (W, h), NIGHT)
    if top: im.paste(dark, (0, 0), g)
    else: im.paste(dark, (0, H - h), g.transpose(Image.FLIP_TOP_BOTTOM))

def wrap(d, text, font, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    if line: out.append(line)
    return out

def lines(d, items, y, x=None, gap=1.18, shadow=True):
    """items: [(texto, fuente, color)]; centra si x es None. Devuelve la y final."""
    for s, f, col in items:
        xx = (W - d.textlength(s, font=f)) / 2 if x is None else x
        if shadow: d.text((xx + 2, y + 4), s, font=f, fill=(0, 0, 0, 120))
        d.text((xx, y), s, font=f, fill=col)
        y += int(f.size * gap)
    return y

def footer(im, n, dark=True):
    d = ImageDraw.Draw(im, "RGBA")
    lg = LOGO.resize((40, 54), Image.LANCZOS); im.paste(lg, (64, H - 104), lg)
    d.text((114, H - 101), "propera.", font=P(36), fill=WHITE if dark else INK)
    t = f"{n}/{N}"; f = I("SemiBold", 28)
    d.text((W - 64 - d.textlength(t, font=f), H - 92), t, font=f, fill=(255, 255, 255, 200) if dark else GREY)

def pill(d, text, cx, y, f, fg, bg, padx=34, h=None):
    w = d.textlength(text, font=f) + 2 * padx; h = h or int(f.size * 1.75)
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), h / 2, fill=bg)
    d.text((cx - w / 2 + padx, y + (h - f.size * 1.25) / 2), text, font=f, fill=fg)
    return w

def card(im, box, r=36):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", (x1 - x0 + 120, y1 - y0 + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 75, x1 - x0 + 60, y1 - y0 + 70), r, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(28)); im.paste(sh, (x0 - 60, y0 - 60), sh)
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle(box, r, fill=(255, 255, 255, 248)); return d

# 1 · portada
def s1():
    im = photo("259251", cx=0.42, cy=0.5); grad(im, True, 760, 235); grad(im, False, 420, 200)
    d = ImageDraw.Draw(im, "RGBA")
    lines(d, [("La paga extra", P(96), WHITE), ("no es dinero", P(96), PURPLE), ("extra.", P(96), PURPLE)], 120)
    pill(d, "Desliza  →", W / 2, 1110, I("Bold", 36), INK, (255, 255, 255, 245))
    footer(im, 1); return im

# 2 · es tu sueldo repartido en 14
def s2():
    im = brand_bg(); d = ImageDraw.Draw(im, "RGBA")
    y = lines(d, [("Es tu sueldo,", P(80), WHITE), ("repartido en 14.", P(80), PURPLE)], 150)
    months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    cells = [(m, False) for m in months] + [("Extra\njun", True), ("Extra\ndic", True)]
    cw, ch, gap = 128, 128, 16; cols = 7; x0 = (W - (cols * cw + (cols - 1) * gap)) / 2; y0 = y + 60
    for i, (lab, ex) in enumerate(cells):
        cx = x0 + (i % cols) * (cw + gap); cy = y0 + (i // cols) * (ch + gap)
        d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 22, fill=(PURPLE + (255,)) if ex else (255, 255, 255, 28),
                            outline=None if ex else (255, 255, 255, 60), width=2)
        f = I("Bold", 28 if ex else 30); col = INK if ex else WHITE
        ls = lab.split("\n"); ty = cy + (ch - len(ls) * 34) / 2
        for l in ls:
            d.text((cx + (cw - d.textlength(l, font=f)) / 2, ty), l, font=f, fill=col); ty += 34
    y = y0 + 2 * ch + gap + 80
    f = I("Medium", 36)
    for l in ["Ejemplo: 21.000 € brutos al año", "= 14 pagas de 1.500 €", "(o 12 de 1.750 € si la tienes prorrateada)"]:
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=SOFT); y += 50
    y += 50
    lines(d, [("La extra no es un premio:", P(48), WHITE), ("ya era tuya.", P(48), PURPLE)], y, shadow=False)
    footer(im, 2); return im

# 3 · llega cuando más se gasta
def s3():
    im = photo("6210765", cx=0.5, cy=0.5); grad(im, True, 640, 240); grad(im, False, 760, 245)
    d = ImageDraw.Draw(im, "RGBA")
    lines(d, [("Y llega justo", P(84), WHITE), ("cuando más", P(84), PURPLE), ("se gasta.", P(84), PURPLE)], 110)
    chips = ["Cena de empresa", "Lotería", "Regalos", "Amigo invisible", "Nochevieja", "Reyes"]
    f = I("SemiBold", 36); rows, row = [], []
    for c in chips:
        test = row + [c]
        if sum(d.textlength(t, font=f) + 68 for t in test) + 18 * (len(test) - 1) > 900: rows.append(row); row = [c]
        else: row = test
    rows.append(row); y = 870
    for r in rows:
        tw = sum(d.textlength(t, font=f) + 68 for t in r) + 18 * (len(r) - 1); x = (W - tw) / 2
        for t in r:
            w = d.textlength(t, font=f) + 68
            d.rounded_rectangle((x, y, x + w, y + 70), 35, fill=(255, 255, 255, 240)); d.text((x + 34, y + 13), t, font=f, fill=INK); x += w + 18
        y += 88
    footer(im, 3); return im

# 4 · y detrás viene enero
def s4():
    im = photo("6963004", cx=0.5, cy=0.2); grad(im, False, 700, 250); grad(im, True, 260, 120)
    d = ImageDraw.Draw(im, "RGBA")
    y = lines(d, [("Y detrás", P(80), WHITE), ("viene enero.", P(80), PURPLE)], 905)
    f = I("Medium", 38); y += 14
    for l in wrap(d, "A muchos les pagan diciembre antes de Navidad… y enero se hace larguísimo.", f, 900):
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=WHITE); y += 50
    footer(im, 4); return im

# 5 · cómo usarla con cabeza
def s5():
    im = photo("6963000", cx=0.5, cy=0.33); grad(im, True, 520, 235); grad(im, False, 300, 200)
    d = ImageDraw.Draw(im, "RGBA")
    lines(d, [("Cómo usarla", P(80), WHITE), ("con cabeza", P(80), PURPLE)], 90)
    steps = ["Antes de cobrarla, apunta lo que ya sabes que vas a pagar en diciembre y enero.",
             "Primero, lo que ya tienes comprometido.",
             "Después, lo que realmente puedes gastar. Y si sobra: ahorro o un capricho."]
    f = I("SemiBold", 34); txt = [wrap(d, s, f, 720) for s in steps]
    hh = sum(len(t) * 46 + 40 for t in txt) + 60; y0 = 1180 - hh
    d = card(im, (90, y0, W - 90, 1180)); y = y0 + 40
    for i, t in enumerate(txt):
        d.ellipse((130, y - 2, 190, y + 58), fill=PURP_D); n = str(i + 1)
        d.text((160 - d.textlength(n, font=P(34)) / 2, y + 4), n, font=P(34), fill=WHITE)
        for j, l in enumerate(t): d.text((214, y + 4 + j * 46), l, font=f, fill=INK)
        y += len(t) * 46 + 40
    footer(im, 5); return im

# 6 · ¿la tienes prorrateada?
def s6():
    im = photo("6963014", cx=0.5, cy=0.25); grad(im, False, 760, 250); grad(im, True, 260, 120)
    d = ImageDraw.Draw(im, "RGBA")
    y = lines(d, [("¿La tienes", P(78), WHITE), ("prorrateada?", P(78), PURPLE)], 800)
    f = I("Medium", 36); y += 10
    for l in wrap(d, "Diciembre no te trae paga extra… pero sí los mismos gastos.", f, 900):
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=WHITE); y += 50
    y += 12; f2 = I("SemiBold", 36)
    for l in wrap(d, "Razón de más para mirar lo que realmente puedes gastar.", f2, 900):
        d.text(((W - d.textlength(l, font=f2)) / 2, y), l, font=f2, fill=PURPLE); y += 50
    footer(im, 6); return im

# 7 · cierre
def s7():
    im = brand_bg(); d = ImageDraw.Draw(im, "RGBA")
    lg = LOGO.resize((222, 299), Image.LANCZOS); im.paste(lg, ((W - 222) // 2, 150), lg)
    y = lines(d, [("Prosperar comienza", P(70), WHITE), ("con orden.", P(70), PURPLE)], 500, shadow=False)
    f = I("Medium", 38); y += 30
    for l in ["Primero, lo que ya tienes comprometido.", "Después, lo que realmente puedes gastar."]:
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=SOFT); y += 52
    pill(d, "Pruébalo gratis · propera.life", W / 2, y + 60, P(42), INK, (255, 255, 255, 250), 46)
    f3 = I("SemiBold", 32); t = "Guárdalo para cuando te llegue la extra."
    d.text(((W - d.textlength(t, font=f3)) / 2, y + 200), t, font=f3, fill=(255, 255, 255, 190))
    footer(im, 7); return im

if __name__ == "__main__":
    for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7], 1):
        fn().save(os.path.join(HERE, f"slide_{i}.png"))
    print("ok")

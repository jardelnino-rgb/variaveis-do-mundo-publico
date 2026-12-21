#!/usr/bin/env python3
"""Variáveis do Mundo - renderizador de vídeo vertical (nuvem).
Uso: render.py <pasta>  (a pasta precisa de voz.mp3, align.json e cenas.json)
cenas.json: [{"inicio": "trecho do roteiro onde a cena começa", "emoji": "🎅",
              "titulo": "TEXTO GRANDE", "sub": "texto menor"}, ...]
"""
import json, math, os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
AZUL1, AZUL2 = (8, 20, 48), (18, 48, 102)
AMARELO, BRANCO = (255, 204, 0), (245, 245, 250)
F800 = os.path.join(HERE, "fonts/Montserrat_wght_800.ttf")
F600 = os.path.join(HERE, "fonts/Montserrat_wght_600.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

al = json.load(open(os.path.join(D, "align.json")))
chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
texto = "".join(chars)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", os.path.join(D, "voz.mp3")]).decode())
total = dur + 1.2

# palavras com tempo
words, cur, cs = [], "", None
for i, c in enumerate(chars):
    if c.isspace():
        if cur:
            words.append((cur, cs, en[i - 1])); cur = ""
    else:
        if not cur: cs = st[i]
        cur += c
if cur: words.append((cur, cs, en[len(chars) - 1]))

# blocos de legenda (até 3 palavras, quebra em pontuação)
blocks, b = [], []
for w in words:
    b.append(w)
    if len(b) == 3 or w[0][-1] in ".,?!:;":
        blocks.append(b); b = []
if b: blocks.append(b)

cenas = json.load(open(os.path.join(D, "cenas.json")))
for c in cenas:
    idx = texto.find(c["inicio"])
    if idx < 0: raise SystemExit("trecho não encontrado: " + c["inicio"])
    c["t"] = 0.0 if idx == 0 else st[idx]

f_tit = lambda s: ImageFont.truetype(F800, s)
f_sub = ImageFont.truetype(F600, 46)
f_leg = ImageFont.truetype(F800, 74)
f_logo = ImageFont.truetype(F800, 34)
f_emo = ImageFont.truetype(EMOJI, 109)

def emoji_img(e):
    im = Image.new("RGBA", (300, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), e, font=f_emo, embedded_color=True)
    return im.crop(im.getbbox()) if im.getbbox() else im

for c in cenas:
    c["emo"] = emoji_img(c["emoji"]) if c.get("emoji") else None

# fundo base: gradiente + estrelas
base = Image.new("RGB", (W, H))
dr = ImageDraw.Draw(base)
for y in range(H):
    k = y / H
    dr.line([(0, y), (W, y)], fill=tuple(int(AZUL1[i] + (AZUL2[i] - AZUL1[i]) * (1 - abs(k - .45) * 1.6 if abs(k - .45) < .6 else 0)) for i in range(3)))
random.seed(7)
stars = [(random.randint(0, W), random.randint(0, H), random.random() * 2 + .6, random.random() * 6.28) for _ in range(140)]

def wrap(txt, font, maxw, d):
    out, line = [], ""
    for w in txt.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    if line: out.append(line)
    return out

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def frame(t):
    im = base.copy()
    d = ImageDraw.Draw(im, "RGBA")
    for x, y, r, ph in stars:
        a = int(90 + 80 * math.sin(t * 1.3 + ph))
        yy = (y - t * 12 * r) % H
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 255, 255, a))
    # anéis do globo
    cx, cy = W // 2, 700
    for k in range(3):
        rr = 330 + k * 70 + 10 * math.sin(t * .8 + k)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(255, 204, 0, 40 - k * 10), width=4)
    # cena atual
    ci = max(i for i, c in enumerate(cenas) if c["t"] <= t + 0.001)
    c = cenas[ci]
    lt = t - c["t"]
    p = ease(lt / .45)
    if c["emo"] is not None:
        s = 2.6 * (0.6 + 0.4 * p) * (1 + 0.03 * math.sin(t * 2.2))
        e = c["emo"].resize((int(c["emo"].width * s), int(c["emo"].height * s)), Image.LANCZOS)
        glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse([cx - 230, cy - 230, cx + 230, cy + 230], fill=(255, 204, 0, int(55 * p)))
        im.paste(glow.filter(ImageFilter.GaussianBlur(60)), (0, 0), glow.filter(ImageFilter.GaussianBlur(60)))
        if p < 1: e.putalpha(e.getchannel("A").point(lambda v: int(v * p)))
        im.paste(e, (cx - e.width // 2, cy - e.height // 2 - int(40 * (1 - p))), e)
        d = ImageDraw.Draw(im, "RGBA")
    # título
    size = c.get("size", 84)
    lines = wrap(c["titulo"], f_tit(size), 940, d)
    y = 1120 + int(60 * (1 - p))
    for ln in lines:
        tw = d.textlength(ln, font=f_tit(size))
        d.text(((W - tw) / 2, y), ln, font=f_tit(size), fill=AMARELO + (int(255 * p),),
               stroke_width=4, stroke_fill=(0, 0, 0, int(160 * p)))
        y += int(size * 1.15)
    if c.get("sub"):
        for ln in wrap(c["sub"], f_sub, 900, d):
            tw = d.textlength(ln, font=f_sub)
            d.text(((W - tw) / 2, y + 10), ln, font=f_sub, fill=BRANCO + (int(230 * p),))
            y += 58
    # logo e barra de progresso
    logo = "VARIÁVEIS DO MUNDO"
    tw = d.textlength(logo, font=f_logo)
    d.rounded_rectangle([(W - tw) / 2 - 28, 92, (W + tw) / 2 + 28, 150], 29, fill=(0, 0, 0, 90), outline=AMARELO + (180,), width=3)
    d.text(((W - tw) / 2, 101), logo, font=f_logo, fill=AMARELO)
    d.rectangle([0, H - 14, int(W * min(1, t / dur)), H], fill=AMARELO)
    # legenda
    bl = next((b for b in blocks if b[0][1] - .05 <= t <= b[-1][2] + .25), None)
    if bl:
        parts = [w[0].upper() for w in bl]
        full = " ".join(parts)
        fw = d.textlength(full, font=f_leg)
        sc = min(1, 980 / fw)
        fnt = ImageFont.truetype(F800, int(74 * sc))
        fw = d.textlength(full, font=fnt)
        x, yl = (W - fw) / 2, 1560
        d.rounded_rectangle([x - 30, yl - 22, x + fw + 30, yl + 100 * sc], 24, fill=(0, 0, 0, 120))
        for w, ptxt in zip(bl, parts):
            ativa = w[1] - .03 <= t <= w[2] + .05
            d.text((x, yl), ptxt, font=fnt, fill=AMARELO if ativa else BRANCO, stroke_width=5, stroke_fill=(0, 0, 0))
            x += d.textlength(ptxt + " ", font=fnt)
    return im

out = os.path.join(D, "video.mp4")
music = (f"aevalsrc='0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.1*t))+0.04*sin(2*PI*164.8*t)*(0.6+0.4*sin(2*PI*0.13*t))"
         f"+0.035*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.07*t))+0.03*sin(2*PI*277.2*t)*(0.5+0.5*sin(2*PI*0.09*t))':s=44100:d={total}")
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", os.path.join(D, "voz.mp3"), "-f", "lavfi", "-i", music,
       "-filter_complex", "[2:a]lowpass=f=900,volume=0.55,afade=t=in:d=1.5,afade=t=out:st=%.2f:d=1.5[m];[1:a]apad[v];[v][m]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5[a]" % (total - 1.5),
       "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "160k", "-t", f"{total}", "-movflags", "+faststart", out]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
n = int(total * FPS)
for i in range(n):
    pr.stdin.write(frame(i / FPS).tobytes())
    if i % 300 == 0: print(f"{i}/{n}", flush=True)
pr.stdin.close(); pr.wait()
print("pronto:", out)

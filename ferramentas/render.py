#!/usr/bin/env python3
"""Variáveis do Mundo - renderizador de vídeo vertical (nuvem).

Uso:
  render.py <pasta>                      gera <pasta>/video.mp4
  render.py <pasta> --previa 2,20,50     gera só quadros PNG nesses segundos (para conferir)

A pasta precisa de voz.mp3, align.json e cenas.json.
cenas.json pode ser:
  - uma lista de cenas, ou
  - {"estilo": "globo|cartao|mapa|contagem", "fundo": "azul|noite|oceano|violeta",
     "legenda": "caixa|contorno|destaque", "transicao": "subir|deslizar|zoom",
     "trilha": "calma|misterio|alegre", "cenas": [...]}
  Campo omitido = escolhido a partir do nome da pasta (cada vídeo sai diferente).
Cena: {"inicio": "trecho exato do roteiro", "emoji": "🎅", "titulo": "TEXTO", "sub": "opcional", "size": 84,
       "grafico": opcional, no lugar do emoji,
       "imagem": opcional, foto de licença livre na pasta (ex.: "img/01.jpg"), no lugar do emoji}
  grafico barras: {"tipo": "barras", "itens": [["Rótulo", 120], ["Outro", 40]]}   (2 a 4 itens, valores >= 0)
  grafico linha:  {"tipo": "linha", "itens": ["1820", "1931", "Hoje"]}            (2 a 5 marcos, da esquerda p/ direita)
  --min 61.5  garante duração mínima do vídeo (a última cena fica mais tempo)
"""
import hashlib, json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = sys.argv[1].rstrip("/")
PREVIA = None
if "--previa" in sys.argv:
    PREVIA = [float(x) for x in sys.argv[sys.argv.index("--previa") + 1].split(",")]
MINDUR = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 0.0
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
AMARELO, BRANCO, PRETO = (255, 204, 0), (245, 245, 250), (0, 0, 0)
F800 = os.path.join(HERE, "fonts/Montserrat_wght_800.ttf")
F600 = os.path.join(HERE, "fonts/Montserrat_wght_600.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

FUNDOS = {  # (escuro, claro) - sempre na família azul da marca
    "azul": ((8, 20, 48), (18, 48, 102)),
    "noite": ((5, 8, 22), (24, 30, 70)),
    "oceano": ((4, 26, 44), (10, 70, 96)),
    "violeta": ((14, 12, 44), (44, 34, 104)),
}
ESTILOS = ["globo", "cartao", "mapa", "contagem"]
LEGENDAS = ["caixa", "contorno", "destaque"]
TRANSICOES = ["subir", "deslizar", "zoom"]
TRILHAS = {  # frequências dos acordes (Hz)
    "calma": [110, 164.8, 220, 277.2],
    "misterio": [98, 146.8, 196, 233.1],
    "alegre": [130.8, 196, 261.6, 329.6],
}

# ---------- dados ----------
raw = json.load(open(os.path.join(D, "cenas.json"), encoding="utf-8"))
cfg = raw if isinstance(raw, dict) else {"cenas": raw}
cenas = cfg["cenas"]
semente = int(hashlib.md5(os.path.basename(D).encode()).hexdigest(), 16)
def escolhe(chave, opcoes, desloc):
    v = cfg.get(chave)
    return v if v in opcoes else list(opcoes)[(semente >> desloc) % len(opcoes)]
ESTILO = escolhe("estilo", ESTILOS, 0)
FUNDO = escolhe("fundo", FUNDOS, 8)
LEGENDA = escolhe("legenda", LEGENDAS, 16)
TRANS = escolhe("transicao", TRANSICOES, 24)
TRILHA = escolhe("trilha", TRILHAS, 32)
print(f"estilo={ESTILO} fundo={FUNDO} legenda={LEGENDA} transicao={TRANS} trilha={TRILHA}", flush=True)

al = json.load(open(os.path.join(D, "align.json")))
chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
texto = "".join(chars)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", os.path.join(D, "voz.mp3")]).decode())
total = max(dur + 1.2, MINDUR)

words, cur, cs = [], "", None
for i, c in enumerate(chars):
    if c.isspace():
        if cur: words.append((cur, cs, en[i - 1])); cur = ""
    else:
        if not cur: cs = st[i]
        cur += c
if cur: words.append((cur, cs, en[len(chars) - 1]))
blocks, b = [], []
maxw = 2 if LEGENDA == "destaque" else 3
for w in words:
    b.append(w)
    if len(b) == maxw or w[0][-1] in ".,?!:;":
        blocks.append(b); b = []
if b: blocks.append(b)

for c in cenas:
    idx = texto.find(c["inicio"])
    if idx < 0: raise SystemExit("trecho não encontrado em cenas.json: " + c["inicio"])
    c["t"] = 0.0 if idx == 0 else st[idx]

# ---------- recursos ----------
_fc = {}
def F(path, s):
    k = (path, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, s)
    return _fc[k]
f_emo = ImageFont.truetype(EMOJI, 109)
def emoji_img(e):
    im = Image.new("RGBA", (300, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), e, font=f_emo, embedded_color=True)
    bb = im.getbbox()
    return im.crop(bb) if bb else im
for c in cenas:
    g = c.get("grafico")
    if g is not None:
        its = g.get("itens") or []
        if g.get("tipo") == "barras":
            if not 2 <= len(its) <= 4 or any(len(x) != 2 or float(x[1]) < 0 for x in its):
                raise SystemExit("grafico barras precisa de 2 a 4 itens [rótulo, valor >= 0]: " + c["inicio"])
        elif g.get("tipo") == "linha":
            if not 2 <= len(its) <= 5: raise SystemExit("grafico linha precisa de 2 a 5 marcos: " + c["inicio"])
        else: raise SystemExit("tipo de grafico desconhecido (use barras ou linha): " + c["inicio"])
for c in cenas:
    c["emo"] = emoji_img(c["emoji"]) if c.get("emoji") else None
    c["img"] = None
    if c.get("imagem"):
        caminho = os.path.join(D, c["imagem"])
        if not os.path.isfile(caminho): raise SystemExit("imagem não encontrada: " + c["imagem"])
        c["img"] = Image.open(caminho).convert("RGB")

def foto_quadro(img, bw, bh, t, t0):
    """Recorta a foto para caber em bw x bh, com zoom lento (efeito Ken Burns)."""
    z = 1.0 + 0.08 * min(1.0, max(0.0, (t - t0) / 6.0))
    esc = max(bw / img.width, bh / img.height) * z
    nw, nh = max(bw, int(img.width * esc)), max(bh, int(img.height * esc))
    r = img.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - bw) // 2, (nh - bh) // 2
    return r.crop((x0, y0, x0 + bw, y0 + bh))

C1, C2 = FUNDOS[FUNDO]
base = Image.new("RGB", (W, H))
dr = ImageDraw.Draw(base)
for y in range(H):
    k = y / H
    m = max(0.0, 1 - abs(k - .45) * 1.6)
    dr.line([(0, y), (W, y)], fill=tuple(int(C1[i] + (C2[i] - C1[i]) * m) for i in range(3)))
rnd = random.Random(semente & 0xffff)
stars = [(rnd.randint(0, W), rnd.randint(0, H), rnd.random() * 2 + .6, rnd.random() * 6.28) for _ in range(140)]
blur_glow = {}

def wrap(txt, font, maxw, d):
    out, line = [], ""
    for w in txt.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    if line: out.append(line)
    return out
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def glow(cx, cy, r, a):
    key = (cx, cy, r)
    if key not in blur_glow:
        g = Image.new("L", (W, H), 0)
        ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        blur_glow[key] = g.filter(ImageFilter.GaussianBlur(60))
    return blur_glow[key].point(lambda v: int(v * a / 255))

# ---------- fundos animados por estilo ----------
def fundo_globo(d, t):
    cx, cy = W // 2, 700
    for k in range(3):
        rr = 330 + k * 70 + 10 * math.sin(t * .8 + k)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=AMARELO + (40 - k * 10,), width=4)

def fundo_cartao(d, t):
    off = (t * 40) % 160
    for x in range(-H, W + H, 160):
        d.line([(x + off, 0), (x + off + H * .5, H)], fill=(255, 255, 255, 10), width=40)

def fundo_mapa(d, t):
    off = (t * 25) % 120
    for x in range(-120, W + 120, 120):
        d.line([(x + off, 0), (x + off, H)], fill=AMARELO + (18,), width=2)
    for y in range(0, H, 120):
        d.line([(0, y), (W, y)], fill=AMARELO + (18,), width=2)

_num = {}
def fundo_contagem(im, t, ci):
    if ci not in _num:
        num = f"{ci + 1:02d}"
        f = F(F800, 620)
        m = Image.new("L", (W, 800), 0)
        md = ImageDraw.Draw(m)
        tw = md.textlength(num, font=f)
        md.text(((W - tw) / 2, 0), num, font=f, fill=22)
        _num[ci] = m
    im.paste(Image.new("RGB", (W, 800), (255, 255, 255)), (int(20 * math.sin(t * .5)), 380), _num[ci])

# ---------- gráficos explicativos ----------
def desenha_grafico(d, g, p, t, dx, y0, y1):
    its = g["itens"]
    if g["tipo"] == "barras":
        n = len(its); vmax = max(float(v) for _, v in its) or 1.0
        fr, fv = F(F600, 40), F(F800, 44)
        alto = (y1 - y0) / n
        for i, (rot, v) in enumerate(its):
            yy = y0 + i * alto
            pi = ease((p * 1.6) - i * 0.18)
            larg = int(760 * (float(v) / vmax) * pi)
            d.text((160 + dx, yy), str(rot), font=fr, fill=BRANCO + (int(240 * p),))
            yb = yy + 54
            d.rounded_rectangle([160 + dx, yb, 920 + dx, yb + 56], 18, fill=(255, 255, 255, int(28 * p)))
            if larg > 4:
                d.rounded_rectangle([160 + dx, yb, 160 + dx + larg, yb + 56], 18, fill=AMARELO + (int(245 * p),))
            vt = f"{float(v):g}"
            d.text((160 + dx + max(larg, 0) + 16 if larg < 600 else 160 + dx + larg - d.textlength(vt, font=fv) - 16, yb + 4),
                   vt, font=fv, fill=(AMARELO if larg < 600 else C1) + (int(255 * pi),))
    else:
        n = len(its); xa, xb, ym = 230 + dx, 850 + dx, (y0 + y1) // 2
        prog = ease(p * 1.3)
        d.line([(xa, ym), (xa + (xb - xa) * prog, ym)], fill=AMARELO + (230,), width=10)
        fr = F(F800, 40 if n <= 3 else 34)
        for i, rot in enumerate(its):
            k = i / (n - 1)
            if prog + 0.001 < k: continue
            x = xa + (xb - xa) * k
            r = 26 + 4 * math.sin(t * 3 + i)
            d.ellipse([x - r, ym - r, x + r, ym + r], fill=AMARELO, outline=PRETO + (160,), width=4)
            lines = wrap(str(rot), fr, 260, d)
            yy = ym - 70 - len(lines) * 46 if i % 2 == 0 else ym + 50
            for ln in lines:
                tw = d.textlength(ln, font=fr)
                d.text((x - tw / 2, yy), ln, font=fr, fill=BRANCO, stroke_width=4, stroke_fill=PRETO + (150,))
                yy += 46

# ---------- quadro ----------
def frame(t):
    im = base.copy()
    d = ImageDraw.Draw(im, "RGBA")
    for x, y, r, ph in stars:
        a = int(90 + 80 * math.sin(t * 1.3 + ph))
        yy = (y - t * 12 * r) % H
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 255, 255, a))
    ci = max(i for i, c in enumerate(cenas) if c["t"] <= t + 0.001)
    c = cenas[ci]
    p = ease((t - c["t"]) / .45)
    if ESTILO == "globo": fundo_globo(d, t)
    elif ESTILO == "cartao": fundo_cartao(d, t)
    elif ESTILO == "mapa": fundo_mapa(d, t)
    else:
        fundo_contagem(im, t, ci)
        d = ImageDraw.Draw(im, "RGBA")

    # deslocamento da transição
    dx = int(W * .35 * (1 - p)) if TRANS == "deslizar" else 0
    dy = int(60 * (1 - p)) if TRANS == "subir" else 0
    zs = (0.75 + 0.25 * p) if TRANS == "zoom" else 1.0

    # posição do emoji e alinhamento do título por estilo
    if ESTILO == "cartao":
        ecx, ecy, escala, alinh, ytit = 300 + dx, 600, 2.1, "esq", 900
    elif ESTILO == "mapa":
        ecx, ecy, escala, alinh, ytit = W // 2 + dx, 640, 2.2, "centro", 1040
    else:
        ecx, ecy, escala, alinh, ytit = W // 2 + dx, 700, 2.6, "centro", 1120

    gr = c.get("grafico")
    foto = c.get("img") if not gr else None
    if foto is not None:
        bx0, by0, bx1, by1 = 90 + dx, 330 - dy, W - 90 + dx, (ytit - 50) - dy
        bw, bh = bx1 - bx0, by1 - by0
        q = foto_quadro(foto, bw, bh, t, c["t"])
        mask = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], 36, fill=int(255 * p))
        im.paste(q, (bx0, by0), mask)
        d = ImageDraw.Draw(im, "RGBA")
        d.rounded_rectangle([bx0, by0, bx1, by1], 36, outline=AMARELO + (int(200 * p),), width=5)
    if ESTILO == "cartao" and not gr and foto is None:
        d.rounded_rectangle([120 + dx, 380, 480 + dx, 820], 40, fill=(255, 255, 255, int(22 * p)), outline=AMARELO + (int(200 * p),), width=5)
    if gr:
        d.rounded_rectangle([90 + dx, 330 - dy, W - 90 + dx, (ytit - 50) - dy], 36, fill=(0, 0, 0, int(70 * p)), outline=AMARELO + (int(120 * p),), width=3)
        desenha_grafico(d, gr, p, t, dx, 390 - dy, (ytit - 110) - dy)
    elif ESTILO == "mapa" and foto is None:
        r = int(250 * zs)
        d.ellipse([ecx - r, ecy - r, ecx + r, ecy + r], fill=AMARELO + (int(235 * p),))
    if c["emo"] is not None and not gr and foto is None:
        if ESTILO != "mapa":
            gl = glow(ecx, ecy, 230, int(55 * p))
            im.paste(Image.new("RGB", (W, H), AMARELO), (0, 0), gl)
        s = escala * (0.6 + 0.4 * p) * zs * (1 + 0.03 * math.sin(t * 2.2))
        e = c["emo"].resize((max(1, int(c["emo"].width * s)), max(1, int(c["emo"].height * s))), Image.LANCZOS)
        if p < 1: e.putalpha(e.getchannel("A").point(lambda v: int(v * p)))
        im.paste(e, (ecx - e.width // 2, ecy - e.height // 2 - dy), e)
        d = ImageDraw.Draw(im, "RGBA")

    # título
    size = int(c.get("size", 84) * (0.9 if ESTILO == "cartao" else 1))
    ft = F(F800, size)
    lines = wrap(c["titulo"], ft, 900 if alinh == "esq" else 940, d)
    y = ytit + dy
    if ESTILO == "mapa":  # título em faixa amarela com texto escuro
        hbox = len(lines) * int(size * 1.15) + 40
        d.rectangle([60 + dx, y - 20, W - 60 + dx, y - 20 + hbox], fill=AMARELO + (int(240 * p),))
    for ln in lines:
        tw = d.textlength(ln, font=ft)
        x = (120 + dx) if alinh == "esq" else (W - tw) / 2 + dx
        if ESTILO == "mapa":
            d.text((x, y), ln, font=ft, fill=C1 + (int(255 * p),))
        else:
            d.text((x, y), ln, font=ft, fill=AMARELO + (int(255 * p),), stroke_width=4, stroke_fill=PRETO + (int(160 * p),))
        y += int(size * 1.15)
    if ESTILO == "mapa": y += 30
    if c.get("sub"):
        fs = F(F600, 46)
        for ln in wrap(c["sub"], fs, 880, d):
            tw = d.textlength(ln, font=fs)
            x = (120 + dx) if alinh == "esq" else (W - tw) / 2 + dx
            d.text((x, y + 10), ln, font=fs, fill=BRANCO + (int(230 * p),))
            y += 58
    if ESTILO == "cartao":
        d.rectangle([120 + dx, ytit - 30, 120 + dx + int(220 * p), ytit - 20], fill=AMARELO)

    # logo e progresso
    logo = "VARIÁVEIS DO MUNDO"
    fl = F(F800, 34)
    tw = d.textlength(logo, font=fl)
    if ESTILO == "cartao":
        d.text((120, 108), logo, font=fl, fill=AMARELO)
        d.rectangle([120, 156, 120 + tw, 160], fill=AMARELO)
    else:
        d.rounded_rectangle([(W - tw) / 2 - 28, 92, (W + tw) / 2 + 28, 150], 29, fill=(0, 0, 0, 90), outline=AMARELO + (180,), width=3)
        d.text(((W - tw) / 2, 101), logo, font=fl, fill=AMARELO)
    if ESTILO == "contagem":
        d.text((W - 190, 1450), f"{ci + 1}/{len(cenas)}", font=F(F600, 40), fill=BRANCO + (150,))
    d.rectangle([0, H - 14, int(W * min(1, t / dur)), H], fill=AMARELO)

    # legenda
    bl = next((b for b in blocks if b[0][1] - .05 <= t <= b[-1][2] + .25), None)
    if bl:
        parts = [w[0].upper() for w in bl]
        tam = 88 if LEGENDA == "destaque" else 74
        fw = d.textlength(" ".join(parts), font=F(F800, tam))
        sc = min(1, 980 / fw)
        fnt = F(F800, int(tam * sc))
        fw = d.textlength(" ".join(parts), font=fnt)
        x, yl = (W - fw) / 2, 1560
        if LEGENDA == "caixa":
            d.rounded_rectangle([x - 30, yl - 22, x + fw + 30, yl + 100 * sc], 24, fill=(0, 0, 0, 120))
        for w, ptxt in zip(bl, parts):
            ativa = w[1] - .03 <= t <= w[2] + .05
            pw = d.textlength(ptxt, font=fnt)
            if LEGENDA == "destaque" and ativa:
                d.rounded_rectangle([x - 14, yl - 10, x + pw + 14, yl + tam * sc * 1.2], 16, fill=AMARELO)
                d.text((x, yl), ptxt, font=fnt, fill=C1)
            else:
                cor = AMARELO if (ativa and LEGENDA != "destaque") else BRANCO
                d.text((x, yl), ptxt, font=fnt, fill=cor, stroke_width=7 if LEGENDA == "contorno" else 5, stroke_fill=PRETO)
            x += d.textlength(ptxt + " ", font=fnt)
    return im

if PREVIA:
    for s in PREVIA:
        frame(s).save(os.path.join(D, f"previa_{s:g}.png"))
    print("prévia pronta"); sys.exit()

out = os.path.join(D, "video.mp4")
fr = TRILHAS[TRILHA]
music = ("aevalsrc='" + "+".join(f"{a}*sin(2*PI*{f}*t)*(0.55+0.45*sin(2*PI*{m}*t))" for a, f, m in
         zip([0.05, 0.04, 0.035, 0.03], fr, [0.1, 0.13, 0.07, 0.09])) + f"':s=44100:d={total}")
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", os.path.join(D, "voz.mp3"), "-f", "lavfi", "-i", music,
       "-filter_complex", "[2:a]lowpass=f=900,volume=0.55,afade=t=in:d=1.5,afade=t=out:st=%.2f:d=1.5[m];[1:a]apad[v];[v][m]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000,pan=stereo|c0=c0|c1=c0[a]" % (total - 1.5),
       "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "160k", "-t", f"{total}", "-movflags", "+faststart", out]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
n = int(total * FPS)
for i in range(n):
    pr.stdin.write(frame(i / FPS).tobytes())
    if i % 300 == 0: print(f"{i}/{n}", flush=True)
pr.stdin.close(); pr.wait()
print("pronto:", out)

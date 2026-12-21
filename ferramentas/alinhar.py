#!/usr/bin/env python3
"""Monta align.json a partir de voz.mp3 e roteiro.txt, sem gastar créditos.
Uso: alinhar.py <pasta>   (lê <pasta>/voz.mp3 e <pasta>/roteiro.txt, grava <pasta>/align.json)

Para quando a voz vem do conector da ElevenLabs, que não devolve a marcação de tempo.
Como funciona: o ffmpeg acha as pausas da narração (silencedetect); cada pausa é
casada com uma pontuação do roteiro (. , ? ! : ;) por programação dinâmica, e as letras
de cada trecho entre pausas são distribuídas no tempo desse trecho. O texto de
roteiro.txt tem que ser exatamente o que foi narrado."""
import json, os, re, subprocess, sys

D = sys.argv[1].rstrip("/")
audio, roteiro = os.path.join(D, "voz.mp3"), os.path.join(D, "roteiro.txt")
txt = open(roteiro, encoding="utf-8").read().strip()
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", audio]).decode())
log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", audio, "-af",
                      "silencedetect=noise=-38dB:d=0.12", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
if len(se) < len(ss): se.append(dur)
pausas = list(zip(ss, se))
ini = pausas[0][1] if pausas and pausas[0][0] < 0.05 else 0.0
fim = pausas[-1][0] if pausas and pausas[-1][1] > dur - 0.05 else dur
meio = [p for p in pausas if p[0] > ini + 0.05 and p[1] < fim - 0.05]

def peso(s):  # tempo de fala aproximado
    return sum(1.0 if c.isalnum() else (0.3 if c.isspace() else 0.2) for c in s)

limites = [m.end() for m in re.finditer(r"[.,?!:;…]+[\"”]?(?=\s)", txt)]
W = peso(txt)
fala = (fim - ini) - sum(b - a for a, b in meio)
esp = [peso(txt[:b]) / W for b in limites]
forte = [txt[b - 1] in ".?!:" for b in limites]
pos, acc, ant = [], 0.0, ini
for a, b in meio:
    acc += a - ant; pos.append(acc / fala); ant = b
B, P, INF = len(limites), len(meio), 1e9
dp = [[INF] * (P + 1) for _ in range(B + 1)]
bk = [[None] * (P + 1) for _ in range(B + 1)]
dp[0][0] = 0
for i in range(B + 1):
    for j in range(P + 1):
        c = dp[i][j]
        if c >= INF: continue
        if i < B and j < P:
            d = abs(esp[i] - pos[j]) * (fim - ini)
            if c + d * d < dp[i + 1][j + 1]: dp[i + 1][j + 1] = c + d * d; bk[i + 1][j + 1] = (i, j, "m")
        if i < B:
            v = c + (2.0 if forte[i] else 0.4)
            if v < dp[i + 1][j]: dp[i + 1][j] = v; bk[i + 1][j] = (i, j, "b")
        if j < P:
            v = c + 3.0 * (meio[j][1] - meio[j][0]) + 0.5
            if v < dp[i][j + 1]: dp[i][j + 1] = v; bk[i][j + 1] = (i, j, "p")
i, j, par = B, P, {}
while (i, j) != (0, 0):
    pi, pj, k = bk[i][j]
    if k == "m": par[pi] = pj
    i, j = pi, pj
ancoras = [(0, ini)]
for bi in sorted(par):
    a, b = meio[par[bi]]
    prox = limites[bi]
    while prox < len(txt) and txt[prox].isspace(): prox += 1
    ancoras += [(limites[bi], a), (prox, b)]
ancoras.append((len(txt), fim))
st, en = [0.0] * len(txt), [0.0] * len(txt)
for x in range(len(ancoras) - 1):
    c0, t0 = ancoras[x]; c1, t1 = ancoras[x + 1]
    if c1 <= c0: continue
    w, t = peso(txt[c0:c1]), t0
    for ci in range(c0, c1):
        st[ci] = t; t += (t1 - t0) * peso(txt[ci]) / w if w else 0; en[ci] = t
json.dump({"characters": list(txt), "character_start_times_seconds": st,
           "character_end_times_seconds": en}, open(os.path.join(D, "align.json"), "w"), ensure_ascii=False)
print(f"align.json pronto: {dur:.1f} s, {len(par)} de {len(meio)} pausas casadas com a pontuação")

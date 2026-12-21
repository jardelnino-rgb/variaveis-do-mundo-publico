#!/usr/bin/env python3
"""Gera a narração (voz Liam, ElevenLabs) com marcação de tempo.
Uso: voz.py <pasta>   (lê <pasta>/roteiro.txt, grava voz.mp3 e align.json)
A chave da ElevenLabs é colocada pelo proxy da nuvem; não guarde chave aqui."""
import base64, json, os, sys, urllib.request

D = sys.argv[1]
texto = open(os.path.join(D, "roteiro.txt"), encoding="utf-8").read().strip()
body = json.dumps({
    "text": texto, "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True},
}).encode()
req = urllib.request.Request(
    "https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_128",
    data=body, headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected"),
                        "Content-Type": "application/json"})
d = json.load(urllib.request.urlopen(req, timeout=300))
open(os.path.join(D, "voz.mp3"), "wb").write(base64.b64decode(d["audio_base64"]))
json.dump(d["alignment"], open(os.path.join(D, "align.json"), "w"))
print("voz pronta:", os.path.join(D, "voz.mp3"))

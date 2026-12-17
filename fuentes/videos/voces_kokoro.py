# Genera las voces naturales de los vídeos con Kokoro TTS (local, sin cuenta).
# pip install kokoro-onnx soundfile
# Modelos: https://github.com/thewh1teagle/kokoro-onnx/releases (kokoro-v1.0.onnx y voices-v1.0.bin)
# Español: voz «ef_dora» (mujer). Inglés: «bf_emma» (mujer, británica).
import json, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin')
TX = json.load(open('textos.json', encoding='utf-8'))
fix = {'es': lambda x: x.replace('400 km', 'cuatrocientos kilómetros').replace(' 7 ', ' siete '),
       'en': lambda x: x.replace(' 7 ', ' seven ').replace('400 kilometres', 'four hundred kilometres')}
for lang, voz, code in (('es', 'ef_dora', 'es'), ('en', 'bf_emma', 'en-gb')):
    for kind, pref in (('mi', 'inicio'), ('mf', 'final')):
        for i, m in enumerate(TX[lang][kind]):
            a, sr = k.create(fix[lang](m), voice=voz, speed=1.0, lang=code)
            sf.write('voz_%s/raw-%s%d.wav' % (lang, pref, i + 1), a, sr)
# Después: filtro de radio con ffmpeg, plan de tiempos (plan.json), render.js y mezcla.py

# Voces en español (España) de los vídeos con Microsoft Edge TTS: voz «es-ES-XimenaNeural».
# pip install edge-tts   ·   necesita ffmpeg en el PATH
# Después: recalcular tiempos en plan.json, render.js y mezcla.py
import json, subprocess
TX = json.load(open('textos.json', encoding='utf-8'))['es']
fix = lambda x: x.replace('400 km', 'cuatrocientos kilómetros').replace(' 7 ', ' siete ')
FILTRO = ('silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
          'highpass=f=90,lowpass=f=9000,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,aecho=0.8:0.85:22:0.08')
for kind, pref in (('mi', 'inicio'), ('mf', 'final')):
    for i, m in enumerate(TX[kind]):
        mp3 = 'voz_es/x-%s%d.mp3' % (pref, i + 1)
        subprocess.run(['edge-tts', '--voice', 'es-ES-XimenaNeural', '--rate=-4%', '--text', fix(m), '--write-media', mp3], check=True)
        subprocess.run(['ffmpeg', '-y', '-i', mp3, '-af', FILTRO, '-ar', '44100', '-ac', '1', 'voz_es/voz-%s%d.wav' % (pref, i + 1)], check=True)

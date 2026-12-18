# -*- coding: utf-8 -*-
"""Ilustraciones vectoriales propias de la web (iconos, EEI, ventana, diagramas)."""
from datos import BALIZAS, CIRCUITO, ARRIBA, ABAJO, SOL_OMEGA, COLOR_HEX
LANG = "es"
def T(es, en): return en if LANG == "en" else es
COL_EN = {"verde": "green", "rojo": "red", "amarillo": "yellow", "azul": "blue"}
LUGAR_EN = {"A": "Explora Room", "B": "Museum Attic", "G": "Human Body", "D": "Titanic", "E": "Touch the Sky", "Z": "Observation Tower"}

# ------------------------------------------------------------------ iconos (trazo, 24×24)
_IC = {
 'cohete': '<path d="M12 2c3 2 5 6 5 10l-2 4H9l-2-4c0-4 2-8 5-10z"/><circle cx="12" cy="10" r="2"/><path d="M9 16l-2 4 3-1M15 16l2 4-3-1"/>',
 'historia': '<path d="M4 4h12a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M8 9h8M8 13h6"/>',
 'flujo': '<rect x="3" y="3" width="7" height="6" rx="1.5"/><rect x="14" y="15" width="7" height="6" rx="1.5"/><path d="M6.5 9v4a2 2 0 0 0 2 2H14"/>',
 'baliza': '<path d="M12 20V10"/><circle cx="12" cy="8" r="2"/><path d="M7.5 3.5a7 7 0 0 0 0 9M16.5 3.5a7 7 0 0 1 0 9"/><path d="M8 21h8"/>',
 'brujula': '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 'antena': '<path d="M5 19l7-14 7 14M8 13h8"/><circle cx="12" cy="5" r="1.5"/>',
 'consola': '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M6 9l3 2-3 2M11 13h5M8 21h8"/>',
 'chip': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'cubo': '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 12l9-5M12 12v10M12 12L3 7"/>',
 'reloj': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'candado': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'descarga': '<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
 'externo': '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
 'idea': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 'ojo': '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 'monitor': '<circle cx="12" cy="7" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'sabias': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'material': '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
 'equipo': '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20a6 6 0 0 1 12 0M14 20a4.5 4.5 0 0 1 8-2.5"/>',
 'mapa': '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 'enchufe': '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>',
 'globo': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
}
def icon(name, size=22):
    return ('<svg class="ico" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>') % (size, size, _IC[name])

# ------------------------------------------------------------------ EEI (silueta propia)
def _panel(x, y, w, h, pre=''):
    s = '<rect x="%g" y="%g" width="%g" height="%g" fill="url(#%ssol)" stroke="#a86a1c" stroke-width=".6"/>' % (x, y, w, h, pre)
    for i in range(1, 8):
        s += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#5a3a10" stroke-width=".35"/>' % (x, y + h * i / 8, x + w, y + h * i / 8)
    s += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#5a3a10" stroke-width=".35"/>' % (x + w / 2, y, x + w / 2, y + h)
    return s

def eei(cls='', pre='e'):
    p = ''
    for x in (8, 42, 228, 262):                       # 4 pares de paneles solares
        p += _panel(x, 6, 30, 78, pre) + _panel(x, 116, 30, 78, pre)
    body = (
        '<rect x="20" y="96" width="260" height="8" rx="2" fill="#c9ced6" stroke="#6b7787" stroke-width=".6"/>'      # armazón
        + ''.join('<line x1="%d" y1="96" x2="%d" y2="104" stroke="#6b7787" stroke-width=".5"/>' % (x, x + 6) for x in range(24, 276, 10))
        + ''.join('<rect x="%g" y="84" width="4" height="32" fill="#9aa3ae"/>' % x for x in (36, 70, 256, 226))
        + '<rect x="120" y="60" width="16" height="80" rx="5" fill="url(#MODID)" stroke="#6b7787" stroke-width=".6"/>'
        + '<rect x="137" y="70" width="26" height="60" rx="7" fill="url(#MODID)" stroke="#6b7787" stroke-width=".6"/>'
        + '<rect x="164" y="80" width="40" height="15" rx="6" fill="url(#MODID)" stroke="#6b7787" stroke-width=".6"/>'
        + '<rect x="164" y="105" width="40" height="15" rx="6" fill="url(#MODID)" stroke="#6b7787" stroke-width=".6"/>'
        + '<rect x="96" y="44" width="18" height="34" fill="#eef1f5" stroke="#9aa3ae" stroke-width=".5"/>'
        + '<rect x="96" y="122" width="18" height="34" fill="#eef1f5" stroke="#9aa3ae" stroke-width=".5"/>'
        + '<line x1="105" y1="78" x2="105" y2="122" stroke="#9aa3ae" stroke-width="2"/>'
    )
    defs = ('<defs><linearGradient id="sol" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0b45a"/><stop offset=".5" stop-color="#c47a1e"/>'
            '<stop offset="1" stop-color="#8a5210"/></linearGradient><linearGradient id="mod" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset=".5" stop-color="#d6dbe2"/><stop offset="1" stop-color="#9aa3ae"/></linearGradient></defs>')
    defs = defs.replace('id="sol"', 'id="%ssol"' % pre).replace('id="mod"', 'id="%smod"' % pre)
    return ('<svg class="%s" viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">%s%s%s</svg>' % (cls, defs, p, body)).replace('MODID', pre + 'mod')

# ------------------------------------------------------------------ ventana de la EEI: Luna y Tierra
def ventana():
    import random
    r = random.Random(4)
    stars = ''.join('<circle cx="%d" cy="%d" r="%.1f" fill="#fff" opacity="%.2f"/>' % (r.randint(40, 460), r.randint(40, 300), r.random() * 1.2 + .3, r.random() * .6 + .3) for _ in range(70))
    craters = ''.join('<circle cx="%d" cy="%d" r="%d" fill="#aeb5bf" opacity=".55"/><circle cx="%d" cy="%d" r="%d" fill="none" stroke="#f6f7f9" stroke-width="1" opacity=".5"/>' % (x, y, s, x - 1, y - 1, s)
                      for x, y, s in [(352, 118, 9), (330, 150, 6), (372, 150, 12), (345, 92, 5), (392, 112, 5), (360, 175, 4)])
    return ('<svg viewBox="0 0 500 500" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="La Luna y la Tierra vistas desde una ventana de la EEI">'
            '<defs><clipPath id="vc"><circle cx="250" cy="250" r="205"/></clipPath>'
            '<radialGradient id="esp" cx=".5" cy=".9" r=".9"><stop offset="0" stop-color="#1d4fa3"/><stop offset=".45" stop-color="#0b1a3a"/><stop offset="1" stop-color="#02050d"/></radialGradient>'
            '<radialGradient id="tie" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#bfe3ff"/><stop offset=".08" stop-color="#5aa9ff"/><stop offset=".35" stop-color="#1f63c6"/><stop offset="1" stop-color="#0b2a66"/></radialGradient>'
            '<radialGradient id="atm" cx=".5" cy=".5" r=".5"><stop offset=".9" stop-color="#bfe3ff" stop-opacity=".9"/><stop offset="1" stop-color="#5aa9ff" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="lun" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#fbfcfd"/><stop offset=".6" stop-color="#d9dde3"/><stop offset="1" stop-color="#8d95a1"/></radialGradient>'
            '<linearGradient id="marco" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2f4f7"/><stop offset=".5" stop-color="#a9b1bc"/><stop offset="1" stop-color="#5f6976"/></linearGradient></defs>'
            '<g clip-path="url(#vc)"><rect width="500" height="500" fill="url(#esp)"/>%s'
            '<circle cx="360" cy="135" r="48" fill="url(#lun)"/>%s'
            '<circle cx="250" cy="1250" r="900" fill="url(#atm)"/><circle cx="250" cy="1250" r="884" fill="url(#tie)"/>'
            '<path d="M60 400q60-18 120-6t110-4 120 10 60 6" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
            '<path d="M120 440q50-14 90-4t90-6" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".4"/>'
            '<g transform="translate(55 190) scale(.42) rotate(-8)">%s</g></g>'
            '<circle cx="250" cy="250" r="214" fill="none" stroke="url(#marco)" stroke-width="22"/>'
            '<circle cx="250" cy="250" r="226" fill="none" stroke="#3a4352" stroke-width="3"/>'
            + ''.join('<circle cx="%.1f" cy="%.1f" r="5" fill="#6b7787" stroke="#e9ecf0" stroke-width="1.5"/>' % (250 + 214 * __import__('math').cos(a * 3.14159 / 4), 250 + 214 * __import__('math').sin(a * 3.14159 / 4)) for a in range(8))
            + '</svg>') % (stars, craters, eei(pre='v').replace('<svg class=""', '<svg'))

# ------------------------------------------------------------------ flujo de la misión
def flujo():
    pasos = [('BRIEFING', 'Open Lab', T('Vídeo, historia', 'Video, story'), '0–4 min'), (T('6 BALIZAS', '6 BEACONS'), T('Parque', 'Park'), T('Brújula de radio', 'Radio compass'), '4–26 min'),
             ('OMEGA', 'Open Lab', T('4 cables, 3 pistas', '4 cables, 3 clues'), '26–31 min'), (T('CONSOLA', 'CONSOLE'), 'Open Lab', T('7 líneas de código', '7 lines of code'), '31–38 min'),
             (T('EN ÓRBITA', 'IN ORBIT'), T('Cierre', 'Closing'), T('Mensaje y certificado', 'Message and certificate'), '38–40 min')]
    s = '<svg viewBox="0 0 1000 190" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"' % T("Fases de la misión", "Mission phases") + '>'
    for i, (t, l, d, m) in enumerate(pasos):
        x = 20 + i * 196
        s += ('<rect x="%d" y="30" width="170" height="120" rx="16" fill="#0b1a3a" stroke="#5aa9ff" stroke-width="1.5"/>'
              '<circle cx="%d" cy="30" r="17" fill="#1f63c6" stroke="#bfe3ff" stroke-width="2"/><text x="%d" y="36" text-anchor="middle" font="800" font-family="monospace" font-weight="800" font-size="16" fill="#fff">%d</text>'
              '<text x="%d" y="78" text-anchor="middle" font-family="monospace" font-weight="800" font-size="17" fill="#fff" letter-spacing="1.5">%s</text>'
              '<text x="%d" y="102" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#bfe3ff">%s</text>'
              '<text x="%d" y="122" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#9fb6dc">%s</text>'
              '<text x="%d" y="178" text-anchor="middle" font-family="monospace" font-size="13" fill="#5aa9ff">%s</text>') % (
                  x, x + 85, x + 85, i + 1, x + 85, t, x + 85, l, x + 85, d, x + 85, m)
        if i < 4:
            s += '<path d="M%d 90h18m-7-7 7 7-7 7" fill="none" stroke="#5aa9ff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % (x + 172)
    return s + '</svg>'

# ------------------------------------------------------------------ circuito de balizas (esquema, no mapa)
def circuito():
    import math
    cx, cy, R = 300, 240, 150
    s = ('<svg viewBox="-70 0 740 480" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Circuito de las 6 balizas y Open Lab">'
         '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#5aa9ff" stroke-width="2" stroke-dasharray="6 8"/>' % (cx, cy, R))
    pts = []
    for i, k in enumerate(CIRCUITO):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    for i in range(6):                                   # flechas de sentido
        a = -math.pi / 2 + (i + .5) * 2 * math.pi / 6
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        rot = math.degrees(a) + 90
        s += '<path d="M-7 -6L5 0L-7 6" transform="translate(%.1f %.1f) rotate(%.1f)" fill="none" stroke="#bfe3ff" stroke-width="2.5"/>' % (x, y, rot - 90 + 90)
    for i, k in enumerate(CIRCUITO):
        b = BALIZAS[k]; x, y = pts[i]
        s += ('<circle cx="%.1f" cy="%.1f" r="34" fill="#0b1a3a" stroke="#bfe3ff" stroke-width="2"/>'
              '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Georgia,serif" font-size="30" font-weight="700" fill="#e9ecf0">%s</text>'
              '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="monospace" font-size="10" font-weight="700" fill="#5aa9ff">%s %d</text>') % (
                  x, y, x, y + 5, b['griego'], x, y + 22, T('EQ', 'TEAM'), i + 1)
        dx = 1 if x > cx + 5 else (-1 if x < cx - 5 else 0)
        tx = x + dx * 44; ty = y + (-62 if y < cy - 100 else (54 if y > cy + 100 else 4))
        anchor = 'start' if dx > 0 else ('end' if dx < 0 else 'middle')
        s += ('<text x="%.1f" y="%.1f" text-anchor="%s" font-family="monospace" font-size="14" font-weight="800" fill="#fff">%s</text>'
              '<text x="%.1f" y="%.1f" text-anchor="%s" font-family="system-ui,sans-serif" font-size="13" fill="#bfe3ff">%s</text>') % (
                  tx, ty, anchor, b['nombre'], tx, ty + 17, anchor, T(b['lugar_corto'], LUGAR_EN[k]))
    s += ('<circle cx="%d" cy="%d" r="52" fill="#1f63c6" stroke="#bfe3ff" stroke-width="2"/>'
          '<text x="%d" y="%d" text-anchor="middle" font-family="monospace" font-size="16" font-weight="800" fill="#fff">BASE</text>'
          '<text x="%d" y="%d" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11.5" fill="#e3eeff">%s</text>') % (cx, cy, cx, cy - 2, cx, cy + 16, T('OMEGA · consola', 'OMEGA · console'))
    return s + '</svg>'

# ------------------------------------------------------------------ matrices de LED de la brújula
def matriz(filas=0, punto=False, apagada=False, titulo='', sub=''):
    s = '<g>'
    for y in range(5):
        for x in range(5):
            on = (punto and x == 2 and y == 2) or (not apagada and 4 - y < filas)
            s += '<rect x="%d" y="%d" width="14" height="14" rx="3" fill="%s"/>' % (12 + x * 22, 12 + y * 22, '#ff3b30' if on else '#2a3140')
    return s + '</g>'

def niveles():
    est = [(0, True, T('Sin señal', 'No signal'), T('punto que parpadea', 'blinking dot')), (1, False, T('Lejos', 'Far'), T('1 fila', '1 row')), (3, False, T('Más cerca', 'Closer'), T('3 filas', '3 rows')),
           (5, False, T('Muy cerca', 'Very close'), T('5 filas', '5 rows')), (5, False, T('¡Aquí! ≈ 1 m', 'Here! ≈ 1 m'), T('los 25 LED parpadean', 'all 25 LEDs blink'))]
    s = '<svg viewBox="0 0 860 200" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Niveles del radar de la brújula">'
    for i, (f, p, t, d) in enumerate(est):
        x = 10 + i * 172
        s += '<rect x="%d" y="10" width="150" height="132" rx="14" fill="#111722" stroke="%s" stroke-width="%s"/>' % (x, '#5aa9ff' if i == 4 else '#3a4352', 3 if i == 4 else 1.5)
        s += '<g transform="translate(%d 14)">%s</g>' % (x + 15, matriz(f, p))
        if i == 4:
            s += '<text x="%d" y="34" font-family="monospace" font-size="18" fill="#ffd27a">✷</text>' % (x + 126)
        s += ('<text x="%d" y="166" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="15" fill="#fff">%s</text>'
              '<text x="%d" y="186" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#9fb6dc">%s</text>') % (x + 75, t, x + 75, d)
    return s + '</svg>'

# ------------------------------------------------------------------ consola de 8 bornas de OMEGA
def bornas(solucion=False):
    W, H = 640, 330
    s = ('<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tapa de 8 bornas de la estación OMEGA%s">'
         '<rect x="10" y="10" width="620" height="310" rx="26" fill="#d9dee5" stroke="#6b7787" stroke-width="2"/>'
         '<text x="320" y="44" text-anchor="middle" font-family="monospace" font-weight="800" font-size="16" fill="#0b1a3a" letter-spacing="3">CÓDIGO ÓRBITA · ANTENA OMEGA</text>') % (
             W, H, ' con la solución' if solucion else '')
    pos = {}
    for fila, lista, y in (('A', ARRIBA, 110), ('B', ABAJO, 240)):
        for i, (col, pin) in enumerate(lista):
            x = 110 + i * 140; pos[(fila, col)] = (x, y)
    if solucion:
        for c1, c2 in SOL_OMEGA.items():
            (x1, y1), (x2, y2) = pos[('A', c1)], pos[('B', c2)]
            s += '<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="#0b1a3a" stroke-width="7" stroke-linecap="round" opacity=".9"/>' % (x1, y1, x1, y1 + 70, x2, y2 - 70, x2, y2)
            s += '<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="#5aa9ff" stroke-width="3" stroke-linecap="round"/>' % (x1, y1, x1, y1 + 70, x2, y2 - 70, x2, y2)
    for (fila, col), (x, y) in pos.items():
        pin = dict(ARRIBA if fila == 'A' else ABAJO)[col]
        s += ('<circle cx="%d" cy="%d" r="30" fill="%s" stroke="#1b2230" stroke-width="3"/><circle cx="%d" cy="%d" r="11" fill="#1b2230"/>'
              '<circle cx="%d" cy="%d" r="5" fill="#c9a24a"/>') % (x, y, COLOR_HEX[col], x, y, x, y)
        ty = y - 42 if fila == 'A' else y + 52
        s += '<text x="%d" y="%d" text-anchor="middle" font-family="monospace" font-size="13" font-weight="700" fill="#3a4352">%s · %s</text>' % (x, ty, T(col, COL_EN[col]), pin)
    s += '<text x="40" y="115" font-family="monospace" font-size="12" font-weight="800" fill="#566174" transform="rotate(-90 40 115)" text-anchor="middle">%s</text>' % T('ARRIBA', 'TOP')
    s += '<text x="40" y="245" font-family="monospace" font-size="12" font-weight="800" fill="#566174" transform="rotate(-90 40 245)" text-anchor="middle">%s</text>' % T('ABAJO', 'BOTTOM')
    return s + '</svg>'

# ------------------------------------------------------------------ cómo detecta OMEGA los cables
def escaneo():
    s = ('<svg viewBox="0 0 760 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cómo detecta OMEGA qué bornas están unidas">'
         '<rect x="20" y="30" width="200" height="240" rx="14" fill="#0b1a3a" stroke="#5aa9ff" stroke-width="1.5"/>'
         '<text x="120" y="60" text-anchor="middle" font-family="monospace" font-weight="800" font-size="15" fill="#fff">micro:bit</text>')
    filas = [('P1', '0', '#ff6b6b', T('pone 0', 'sets 0')), ('P2', '1', '#9fb6dc', T('escucha', 'listens')), ('P14', '0', '#ff6b6b', T('lee 0 → ¡unida a P1!', 'reads 0 → linked to P1!')), ('P13', '1', '#9fb6dc', T('escucha', 'listens'))]
    for i, (p, v, c, t) in enumerate(filas):
        y = 100 + i * 45
        s += ('<text x="45" y="%d" font-family="monospace" font-size="15" font-weight="700" fill="#bfe3ff">%s</text>'
              '<rect x="150" y="%d" width="44" height="26" rx="6" fill="%s"/><text x="172" y="%d" text-anchor="middle" font-family="monospace" font-weight="800" font-size="15" fill="#0b1a3a">%s</text>'
              '<line x1="220" y1="%d" x2="420" y2="%d" stroke="#6b7787" stroke-width="2"/>'
              '<circle cx="440" cy="%d" r="15" fill="%s" stroke="#1b2230" stroke-width="2"/>'
              '<text x="560" y="%d" font-family="system-ui,sans-serif" font-size="14" fill="#e3eeff">%s</text>') % (
                  y, p, y - 18, c, y, v, y - 5, y - 5, y - 5, ['#1f9d55', '#d7263d', '#1e6fd9', '#f2c200'][i], y, t)
    s += '<path d="M455 95 C515 95 515 185 455 185" fill="none" stroke="#5aa9ff" stroke-width="4" stroke-linecap="round"/>'
    s += '<text x="508" y="145" font-family="monospace" font-size="12" fill="#5aa9ff">%s</text>' % T('cable', 'wire')
    s += '<text x="380" y="292" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#9fb6dc">%s</text>' % T('Los pines que escuchan tienen su resistencia interna a 1. Ningún pin se pone a 1: no hay cortocircuito posible.', 'Listening pins use their internal pull-up (reading 1). No pin is ever set to 1, so a short circuit is impossible.')
    return s + '</svg>'

# ------------------------------------------------------------------ conexiones de la baliza
def conexiones_baliza():
    return ('<svg viewBox="0 0 760 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Conexiones de la baliza">'
            '<rect x="250" y="70" width="260" height="200" rx="12" fill="#14181f" stroke="#6b7787" stroke-width="2"/>'
            '<text x="380" y="98" text-anchor="middle" font-family="monospace" font-weight="800" font-size="14" fill="#e9ecf0">Shield Keyestudio</text>'
            '<rect x="300" y="118" width="160" height="70" rx="8" fill="#0b1a3a" stroke="#5aa9ff"/><text x="380" y="158" text-anchor="middle" font-family="monospace" font-weight="800" font-size="15" fill="#fff">micro:bit V2</text>'
            '<text x="380" y="214" text-anchor="middle" font-family="monospace" font-size="12" fill="#ffd27a">' + T('puente V2 → 5V', 'V2 jumper → 5V') + '</text>'
            '<rect x="268" y="232" width="62" height="24" rx="4" fill="#2a3140" stroke="#5aa9ff"/><text x="299" y="249" text-anchor="middle" font-family="monospace" font-size="12" fill="#bfe3ff">IIC</text>'
            '<rect x="430" y="232" width="62" height="24" rx="4" fill="#2a3140" stroke="#ff8a3d"/><text x="461" y="249" text-anchor="middle" font-family="monospace" font-size="12" fill="#ffd0b0">pin 1</text>'
            # LCD
            '<rect x="20" y="40" width="190" height="88" rx="8" fill="#1d4f2a" stroke="#0e2b16" stroke-width="2"/>'
            '<rect x="34" y="56" width="162" height="48" rx="3" fill="#1b3f9e"/>'
            '<text x="42" y="76" font-family="monospace" font-weight="700" font-size="13" fill="#e8f2ff">ORDEN: ???????</text><text x="42" y="96" font-family="monospace" font-weight="700" font-size="13" fill="#e8f2ff">NUMERO: ??</text>'
            '<text x="115" y="148" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="14" fill="#fff">LCD 1602 I2C (HW-61)</text>'
            '<text x="115" y="166" text-anchor="middle" font-family="monospace" font-size="11.5" fill="#9fb6dc">' + T('dirección 39 (0x27) · o 63 (0x3F)', 'address 39 (0x27) · or 63 (0x3F)') + '</text>'
            '<path d="M115 175 V290 H299 V256" fill="none" stroke="#5aa9ff" stroke-width="3"/>'
            '<text x="120" y="210" font-family="monospace" font-size="12" fill="#bfe3ff">SDA → 20</text><text x="120" y="228" font-family="monospace" font-size="12" fill="#bfe3ff">SCL → 19</text>'
            '<text x="120" y="246" font-family="monospace" font-size="12" fill="#bfe3ff">VCC → V2</text><text x="120" y="264" font-family="monospace" font-size="12" fill="#bfe3ff">GND → G</text>'
            # arcade
            '<circle cx="660" cy="100" r="46" fill="#d7263d" stroke="#5a0f1b" stroke-width="5"/><circle cx="660" cy="100" r="30" fill="#ff5a6a"/>'
            '<text x="660" y="172" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="14" fill="#fff">' + T('Pulsador arcade', 'Arcade button') + '</text>'
            '<path d="M660 182 V300 H461 V256" fill="none" stroke="#ff8a3d" stroke-width="3"/>'
            '<text x="580" y="222" font-family="monospace" font-size="12" fill="#ffd0b0">COM → S</text><text x="580" y="240" font-family="monospace" font-size="12" fill="#ffd0b0">NO → G</text>'
            '<text x="580" y="258" font-family="monospace" font-size="12" fill="#9fb6dc">' + T('NC: sin usar', 'NC: unused') + '</text>'
            '<text x="380" y="40" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#9fb6dc">' + T('Alimentación: batería USB (con modo de baja corriente)', 'Power: USB power bank (with low-current mode)') + '</text>'
            '</svg>')

# ------------------------------------------------------------------ cronograma
def cronograma():
    tramos = [(0, 4, 'Briefing', '#5aa9ff'), (4, 26, T('6 balizas por el Parque', '6 beacons around the Park'), '#1f63c6'), (26, 31, 'OMEGA', '#7a5cf0'),
              (31, 38, T('Consola', 'Console'), '#1f9d6b'), (38, 40, T('Cierre', 'Closing'), '#d98a00')]
    k = 920 / 40
    s = '<svg viewBox="0 0 960 120" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cronograma de 40 minutos">'
    for a, b, t, c in tramos:
        x = 20 + a * k; w = (b - a) * k
        s += '<rect x="%.1f" y="20" width="%.1f" height="46" rx="8" fill="%s" stroke="#0b1a3a" stroke-width="2"/>' % (x, w, c)
        if w > 60:
            s += '<text x="%.1f" y="49" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="14" fill="#fff">%s</text>' % (x + w / 2, t)
        else:
            s += '<text x="%.1f" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="12.5" fill="#0b1a3a">%s</text>' % (x + w / 2, t)
    for m in (0, 4, 26, 31, 38, 40):
        s += '<text x="%.1f" y="112" text-anchor="middle" font-family="monospace" font-size="12" fill="#566174">%d′</text>' % (20 + m * k, m)
    return s + '</svg>'

# ------------------------------------------------------------------ mensajes de radio
def radio():
    return ('<svg viewBox="0 0 760 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mensajes de radio entre balizas, brújulas y base">'
            + ''.join('<rect x="%d" y="20" width="170" height="52" rx="12" fill="#0b1a3a" stroke="#5aa9ff"/><text x="%d" y="52" text-anchor="middle" font-family="monospace" font-weight="800" font-size="15" fill="#fff">%s</text>' % (x, x + 85, t)
                      for x, t in ((20, T('BALIZA', 'BEACON')), (295, T('BRÚJULA', 'COMPASS')), (570, 'BASE (MB-16)')))
            + '<line x1="105" y1="72" x2="105" y2="235" stroke="#6b7787" stroke-dasharray="4 4"/><line x1="380" y1="72" x2="380" y2="235" stroke="#6b7787" stroke-dasharray="4 4"/><line x1="655" y1="72" x2="655" y2="235" stroke="#6b7787" stroke-dasharray="4 4"/>'
            '<path d="M105 105H372m-8-6 8 6-8 6" fill="none" stroke="#5aa9ff" stroke-width="2.5"/><text x="240" y="98" text-anchor="middle" font-family="monospace" font-size="13" fill="#0b1a3a">' + T('B:A  · latido cada segundo', 'B:A  · heartbeat every second') + '</text>'
            '<path d="M105 150H372m-8-6 8 6-8 6" fill="none" stroke="#1f9d6b" stroke-width="2.5"/><text x="240" y="143" text-anchor="middle" font-family="monospace" font-size="13" fill="#0b1a3a">' + T('C:A:&lt;orden&gt;:&lt;nº&gt; · al pulsar', 'C:A:&lt;order&gt;:&lt;no.&gt; · on press') + '</text>'
            '<path d="M655 195H388m8-6-8 6 8 6" fill="none" stroke="#d98a00" stroke-width="2.5"/><text x="520" y="188" text-anchor="middle" font-family="monospace" font-size="13" fill="#0b1a3a">OK:3 · M:3:texto</text>'
            '<text x="520" y="222" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12.5" fill="#566174">' + T('solo reacciona la brújula del equipo 3', 'only team 3\'s compass reacts') + '</text>'
            '</svg>')

# ------------------------------------------------------------------ ilustraciones de las piezas (dibujadas a partir de las fotos)
_FONDO = ('<defs><radialGradient id="%sbg" cx=".5" cy=".35" r=".8"><stop offset="0" stop-color="#1d4fa3"/><stop offset=".6" stop-color="#0b1a3a"/>'
          '<stop offset="1" stop-color="#050b1c"/></radialGradient></defs><rect width="100%%" height="100%%" rx="18" fill="url(#%sbg)"/>')

def _leds(x0, y0, paso, r, filas=5, parp=False):
    s = ''
    for y in range(5):
        for x in range(5):
            on = 4 - y < filas
            s += '<rect x="%g" y="%g" width="%g" height="%g" rx="1.5" fill="%s"/>' % (x0 + x * paso, y0 + y * paso, r, r * 1.4, '#ff3b30' if on else '#2a2f38')
            if on: s += '<rect x="%g" y="%g" width="%g" height="%g" rx="3" fill="#ff3b30" opacity=".25"/>' % (x0 + x * paso - 3, y0 + y * paso - 3, r + 6, r * 1.4 + 6)
    return s

def ilus_brujula():
    """Mini satélite visto de frente, con la micro:bit encendida en modo radar."""
    s = '<svg viewBox="0 0 520 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustración de la brújula de mini satélite">' + _FONDO % ('b', 'b')
    for i in range(30):
        s += '<circle cx="%d" cy="%d" r="1" fill="#fff" opacity=".5"/>' % ((i * 97) % 520, (i * 53) % 340)
    # paneles solares
    for x in (34, 100, 356, 422):
        s += '<rect x="%d" y="120" width="62" height="110" rx="5" fill="#f2c200" stroke="#8a6d00" stroke-width="3"/>' % x
        s += ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#8a6d00" stroke-width="2"/>' % (x + 4, 120 + k * 22, x + 58, 120 + k * 22) for k in range(1, 5))
        s += '<line x1="%d" y1="124" x2="%d" y2="226" stroke="#8a6d00" stroke-width="2"/>' % (x + 31, x + 31)
    s += '<rect x="102" y="168" width="316" height="14" fill="#d8b000"/>'
    # antena parabólica
    s += '<path d="M260 72 L245 30" stroke="#d8b000" stroke-width="8" stroke-linecap="round"/><circle cx="243" cy="26" r="10" fill="#f2c200" stroke="#8a6d00" stroke-width="3"/>'
    s += '<path d="M222 78 Q262 40 304 52 Q290 86 222 78z" fill="#f2c200" stroke="#8a6d00" stroke-width="3"/>'
    # cuerpo
    s += '<rect x="170" y="80" width="180" height="220" rx="26" fill="#f2c200" stroke="#8a6d00" stroke-width="4"/>'
    s += '<rect x="214" y="122" width="92" height="98" rx="18" fill="#111722" stroke="#8a6d00" stroke-width="3"/>'
    s += '<rect x="236" y="104" width="48" height="24" rx="12" fill="#111722"/><circle cx="249" cy="116" r="5" fill="#c9a24a"/><circle cx="271" cy="116" r="5" fill="#c9a24a"/>'
    s += _leds(230, 136, 15, 9, 4)
    s += '<rect x="186" y="160" width="20" height="20" rx="3" fill="#111722"/><text x="196" y="152" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="13" fill="#5a4600">A</text>'
    s += '<circle cx="325" cy="170" r="12" fill="#111722"/><text x="325" y="152" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="13" fill="#5a4600">B</text>'
    s += '<text x="260" y="272" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="40" fill="#111722" letter-spacing="-1">esero</text>'
    # ondas de radio
    s += ''.join('<path d="M%d 60 a%d %d 0 0 1 0 %d" fill="none" stroke="#5aa9ff" stroke-width="3" opacity="%.2f"/>' % (440 + k * 16, 30 + k * 12, 30 + k * 12, 60 + k * 24, 1 - k * .25) for k in range(3))
    return s + '</svg>'

def ilus_baliza():
    """Caja de la baliza con la pantalla mostrando el fragmento y el pulsador arcade."""
    s = '<svg viewBox="0 0 520 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustración de una baliza">' + _FONDO % ('k', 'k')
    # caja (tapa vista en perspectiva suave)
    s += '<path d="M80 130 L260 80 L450 120 L270 175z" fill="#e9ecf0" stroke="#6b7787" stroke-width="3"/>'
    s += '<path d="M80 130 L270 175 L270 300 L90 250z" fill="#c9ced6" stroke="#6b7787" stroke-width="3"/>'
    s += '<path d="M270 175 L450 120 L440 245 L270 300z" fill="#a9b1bc" stroke="#6b7787" stroke-width="3"/>'
    # pantalla en el frente
    s += '<g transform="matrix(1 .24 0 1 108 182)"><rect width="140" height="56" rx="6" fill="#0c1f52"/><rect x="8" y="8" width="124" height="40" rx="3" fill="#1b3f9e"/>'
    s += '<text x="14" y="25" font-family="monospace" font-weight="700" font-size="11.5" fill="#e8f2ff">ORDEN: ???????</text><text x="14" y="42" font-family="monospace" font-weight="700" font-size="11.5" fill="#e8f2ff">NUMERO: ??</text></g>'
    # placa
    s += '<g transform="matrix(1 -.3 0 1 300 220)"><rect width="110" height="34" rx="6" fill="#0b1a3a"/><text x="55" y="23" text-anchor="middle" font-family="monospace" font-weight="800" font-size="15" fill="#fff" letter-spacing="2">α ALFA</text></g>'
    # pulsador arcade en la tapa
    s += '<ellipse cx="300" cy="118" rx="46" ry="20" fill="#5a0f1b"/><ellipse cx="300" cy="110" rx="38" ry="16" fill="#d7263d"/><ellipse cx="294" cy="106" rx="16" ry="5" fill="#ff8a95" opacity=".7"/>'
    # ondas
    s += ''.join('<path d="M%d %d a%d %d 0 0 1 %d 0" fill="none" stroke="#5aa9ff" stroke-width="3" opacity="%.2f"/>' % (300 - 30 - k * 18, 78 - k * 10, 30 + k * 18, 22 + k * 8, 60 + k * 36, 1 - k * .3) for k in range(3))
    return s + '</svg>'

def ilus_omega():
    """Caja estanca de OMEGA con las 8 bornas, cables y la pantalla."""
    s = '<svg viewBox="0 0 520 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustración de la estación OMEGA">' + _FONDO % ('o', 'o')
    s += '<rect x="110" y="26" width="300" height="290" rx="22" fill="#c9ced6" stroke="#6b7787" stroke-width="4"/>'
    s += ''.join('<circle cx="%d" cy="%d" r="7" fill="#9aa3ae"/>' % (x, y) for x in (130, 390) for y in (46, 296))
    s += '<rect x="140" y="52" width="240" height="120" rx="14" fill="#2f7f86" stroke="#1d5a60" stroke-width="3"/>'
    s += '<text x="260" y="72" text-anchor="middle" font-family="monospace" font-weight="800" font-size="11" fill="#f2c200" letter-spacing="2">CÓDIGO ÓRBITA</text>'
    pos = {}
    for fila, lista, y in (('A', ARRIBA, 98), ('B', ABAJO, 146)):
        for i, (col, pin) in enumerate(lista):
            pos[(fila, col)] = (176 + i * 56, y)
    for (fila, col), (x, y) in pos.items():
        s += '<circle cx="%d" cy="%d" r="14" fill="%s" stroke="#1b2230" stroke-width="2.5"/><circle cx="%d" cy="%d" r="5" fill="#1b2230"/>' % (x, y, COLOR_HEX[col], x, y)
    # dos cables puestos y dos sueltos
    for c1, c2 in (('verde', 'amarillo'), ('amarillo', 'rojo')):
        (x1, y1), (x2, y2) = pos[('A', c1)], pos[('B', c2)]
        s += '<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="#0b1a3a" stroke-width="5" stroke-linecap="round"/>' % (x1, y1, x1 - 30, y1 + 20, x2 + 30, y2 - 20, x2, y2)
    s += '<path d="M430 200 q40 20 20 60 t40 50" fill="none" stroke="#0b1a3a" stroke-width="5" stroke-linecap="round"/><circle cx="430" cy="200" r="7" fill="#d7263d"/>'
    s += '<path d="M80 210 q-40 30 -10 70" fill="none" stroke="#0b1a3a" stroke-width="5" stroke-linecap="round"/><circle cx="80" cy="210" r="7" fill="#1e6fd9"/>'
    s += '<rect x="170" y="190" width="180" height="96" rx="10" fill="#2f7f86" stroke="#1d5a60" stroke-width="3"/>'
    s += '<rect x="186" y="204" width="148" height="50" rx="4" fill="#1b3f9e"/>'
    s += '<text x="194" y="225" font-family="monospace" font-weight="700" font-size="12.5" fill="#e8f2ff">Cables: 2/4</text><text x="194" y="244" font-family="monospace" font-weight="700" font-size="12.5" fill="#e8f2ff">Faltan cables</text>'
    s += '<text x="260" y="276" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="17" fill="#f2c200">esero</text>'
    return s + '</svg>'

def ilus_tapa():
    """Tapa trasera de la brújula: logo del Club Robótica Granada y «CÓDIGO ÓRBITA»."""
    s = '<svg viewBox="0 0 520 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustración de la tapa de la brújula con el logo del Club Robótica Granada">' + _FONDO % ('t', 't')
    s += '<rect x="120" y="30" width="280" height="280" rx="34" fill="#f2c200" stroke="#8a6d00" stroke-width="4"/>'
    s += ''.join('<circle cx="%d" cy="%d" r="11" fill="#8a6d00"/><circle cx="%d" cy="%d" r="6" fill="#050b1c"/>' % (x, y, x, y) for x in (150, 370) for y in (60, 280))
    s += '<text x="260" y="98" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="900" font-size="24" fill="#111722" letter-spacing="1">CÓDIGO ÓRBITA</text>'
    s += '<text x="260" y="222" text-anchor="middle" font-family="Impact,\'Arial Black\',system-ui,sans-serif" font-weight="900" font-size="104" fill="#111722" letter-spacing="-3">CRG</text>'
    s += '<text x="260" y="258" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="13" fill="#111722" letter-spacing="3">CLUB ROBÓTICA GRANADA</text>'
    return s + '</svg>'

def ilus_codigo():
    """Consola con las 7 líneas del programa (sin desvelar la solución)."""
    s = '<svg viewBox="0 0 520 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s">' % T('Ilustración de la consola con el programa', 'Illustration of the console with the program') + _FONDO % ('c', 'c')
    s += '<rect x="60" y="34" width="400" height="250" rx="16" fill="#0a1530" stroke="#5aa9ff" stroke-width="3"/>'
    s += '<rect x="60" y="34" width="400" height="34" rx="16" fill="#12306b"/><rect x="60" y="54" width="400" height="14" fill="#12306b"/>'
    s += ''.join('<circle cx="%d" cy="51" r="6" fill="%s"/>' % (x, c) for x, c in ((84, '#ff5f57'), (104, '#febc2e'), (124, '#28c840')))
    s += '<text x="300" y="57" text-anchor="middle" font-family="monospace" font-weight="700" font-size="14" fill="#bfe3ff">%s</text>' % T('CONTROL DE MISIÓN', 'MISSION CONTROL')
    for i in range(7):
        y = 94 + i * 25
        s += '<text x="82" y="%d" font-family="monospace" font-size="15" fill="#5a6f94">%d</text>' % (y, i + 1)
        s += '<text x="108" y="%d" font-family="monospace" font-weight="700" font-size="17" fill="#d8e8ff">eei.<tspan fill="#7cc4ff">???????</tspan>(<tspan fill="#9ff0c9">??</tspan>);</text>' % y
    s += '<rect x="310" y="240" width="130" height="32" rx="8" fill="#1f63c6"/><text x="375" y="261" text-anchor="middle" font-family="monospace" font-weight="800" font-size="13" fill="#fff">%s</text>' % T('▶ TRANSMITIR', '▶ TRANSMIT')
    s += '<path d="M470 40 l20 -14 M470 60 l26 0 M470 80 l20 14" stroke="#5aa9ff" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
    return s + '</svg>'

def ruta_chips(orden):
    """Fila de círculos con las letras griegas de una ruta."""
    return ''.join('<span class="rc%s">%s</span>' % (' ini' if i == 0 else '', BALIZAS[k]['griego']) for i, k in enumerate(orden))

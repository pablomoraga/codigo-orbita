# -*- coding: utf-8 -*-
# Chuleta del monitor (A4, 2 páginas) → HTML → PDF
import datos as D, html
def esc(s): return html.escape(s, quote=False)

def omega_sol_svg():
    xs = [40, 100, 160, 220]
    pos_top = {c: x for x, (c, _) in zip(xs, D.ARRIBA)}
    pos_bot = {c: x for x, (c, _) in zip(xs, D.ABAJO)}
    s = ['<svg viewBox="0 0 260 150" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="256" height="146" rx="10" fill="#0b1d3a"/>']
    for c, b in D.SOL_OMEGA.items():
        s.append(f'<line x1="{pos_top[c]}" y1="40" x2="{pos_bot[b]}" y2="110" stroke="{D.COLOR_HEX[c]}" stroke-width="5" stroke-linecap="round"/>')
    for x, (c, pin) in zip(xs, D.ARRIBA):
        s.append(f'<circle cx="{x}" cy="40" r="12" fill="{D.COLOR_HEX[c]}" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{x}" y="20" fill="#9fd8f2" font-family="DejaVu Sans Mono" font-size="10" text-anchor="middle">{pin}</text>')
    for x, (c, pin) in zip(xs, D.ABAJO):
        s.append(f'<circle cx="{x}" cy="110" r="12" fill="{D.COLOR_HEX[c]}" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{x}" y="140" fill="#9fd8f2" font-family="DejaVu Sans Mono" font-size="10" text-anchor="middle">{pin}</text>')
    s.append('</svg>')
    return "".join(s)

CSS = '''
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:"Poppins","DejaVu Sans",sans-serif;color:#13233a;font-size:7.9pt}
.pg{width:210mm;height:297mm;padding:8mm 9mm 7mm;position:relative;page-break-after:always;overflow:hidden}
.hdr{display:flex;justify-content:space-between;align-items:center;background:#0b1d3a;color:#fff;border-radius:2.5mm;padding:2.4mm 4mm;border-bottom:1.2mm solid #ffb02e}
.hdr b{font-size:12pt;letter-spacing:.12em;white-space:nowrap}.hdr span{white-space:nowrap}.hdr span{font-family:"DejaVu Sans Mono";font-size:7.5pt;letter-spacing:.16em;color:#ffd27a}
h2{font-size:9.2pt;margin:2.3mm 0 1.1mm;color:#0b1d3a;letter-spacing:.05em;display:flex;align-items:center;gap:1.6mm}
h2 i{font-style:normal;background:#ffb02e;color:#0b1d3a;border-radius:1mm;padding:0 1.6mm;font-family:"DejaVu Sans Mono";font-size:8pt}
table{border-collapse:collapse;width:100%}
th,td{border:.25mm solid #c9d6e4;padding:.7mm 1.3mm;text-align:left;vertical-align:top;line-height:1.25}
th{background:#e8f0f9;font-size:7.6pt;letter-spacing:.04em}
td.m,.m{font-family:"DejaVu Sans Mono";font-size:7.4pt}
.scr td:first-child{white-space:nowrap}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}.g3{display:grid;grid-template-columns:1.1fr .9fr;gap:3.5mm}
.code{background:#0b1d3a;color:#d5e1ec;border-radius:2mm;padding:1.8mm 3mm;font-family:"DejaVu Sans Mono";font-size:8.2pt;line-height:1.45}
.code b{color:#35c4f0;font-weight:400}.code em{color:#7a8ea3;font-style:normal;font-size:7.4pt}
.box{border:.3mm solid #c9d6e4;border-radius:2mm;padding:1.8mm 2.4mm;line-height:1.38}
.warn{background:#fff4e0;border-color:#ffcf80}
.ok{background:#eafaf0;border-color:#9fe0b6}
ul{margin:.4mm 0 0;padding-left:4.2mm}li{margin:.35mm 0;line-height:1.32}
.ftr{position:absolute;left:9mm;right:9mm;bottom:4mm;font-family:"DejaVu Sans Mono";font-size:6.2pt;color:#7a8ea3;display:flex;justify-content:space-between}
.dot{display:inline-block;width:2.6mm;height:2.6mm;border-radius:50%;vertical-align:-.3mm;margin-right:.8mm;border:.2mm solid #0003}
'''

def dot(c): return f'<span class="dot" style="background:{D.COLOR_HEX[c]}"></span>'

def pagina1():
    sol = D.solucion()
    filas = []
    for paso, nombre, orden, num in sol:
        if nombre == "OMEGA":
            lugar, mb = "Base · estaciones OMEGA 1 y 2", "MB-07 / MB-08"
        else:
            b = next(v for v in D.BALIZAS.values() if v["nombre"] == nombre)
            lugar, mb = b["lugar"], b["mb"]
        filas.append(f'<tr><td class="m"><b>{paso}</b></td><td><b>{nombre}</b></td><td>{esc(lugar)}</td>'
                     f'<td class="m"><b>{orden}</b></td><td class="m"><b>{num}</b></td><td class="m">{mb}</td></tr>')
    rutas = "".join(f'<tr><td class="m"><b>{e}</b></td><td class="m">{D.mb_brujula(e)}</td><td>' +
                    " → ".join(D.BALIZAS[x]["nombre"] for x in D.ruta(e)) + ' → OMEGA → consola</td></tr>' for e in range(1, 7))
    codigo = "<br>".join(f'<b>eei.</b>{orden}({num}); <em>// paso {paso} · {nombre}</em>' for paso, nombre, orden, num in sol)
    arr = "".join(f'<tr><td>{dot(c)}{c} (arriba)</td><td class="m">{pin}</td><td>→ {dot(D.SOL_OMEGA[c])}<b>{D.SOL_OMEGA[c]}</b> (abajo)</td>'
                  f'<td class="m">{dict(D.ABAJO)[D.SOL_OMEGA[c]]}</td></tr>' for c, pin in D.ARRIBA)
    return f'''<div class="pg"><div class="hdr"><b>{D.TITULO} · CHULETA DEL MONITOR</b><span>NO ENSEÑAR A LOS EQUIPOS</span></div>
<h2><i>1</i> SOLUCIÓN COMPLETA · MISMO ORDEN PARA LOS 6 EQUIPOS</h2>
<div class="box" style="margin:0 0 1.6mm"><b>El orden del programa NO depende del equipo ni de su recorrido:</b> todos los equipos escriben en la consola estas 7 líneas en este orden exacto (el del manual de vuelo de la pág. 4 del cuaderno). Si cambian el orden, la consola marca error en las líneas descolocadas.</div>
<table><tr><th>Paso</th><th>Baliza</th><th>Dónde está</th><th>Orden</th><th>Nº</th><th>micro:bit</th></tr>{"".join(filas)}</table>
<div class="g3" style="margin-top:2.6mm"><div class="code">{codigo}</div>
<div class="box"><b>La consola también acepta:</b> VELOCIDAD 28 000 o 27 600, y las órdenes con tilde (ENERGÍA). Avisa de cada error línea a línea; desde el 2.º intento ofrece «Pedir ayuda a Control».<br><b>Si una baliza falla:</b> dicta su orden y su número desde esta tabla. Nadie se queda sin final.</div></div>
<h2><i>2</i> RUTAS DE LOS EQUIPOS (TODOS EN EL MISMO SENTIDO)</h2>
<table><tr><th>Equipo</th><th>Brújula</th><th>Recorrido</th></tr>{rutas}</table>
<div class="m" style="margin-top:1mm;font-size:7.4pt;color:#4d6276">Con menos equipos: cuadernos 1, 2, 3… · Salidas escalonadas 1–2 min · La brújula muestra EQn al encenderla y con A+B.</div>
<h2><i>3</i> ESTACIÓN OMEGA · RETO DE LA ANTENA (2 ESTACIONES IGUALES)</h2>
<div class="g3"><div>
<table><tr><th>Borna de arriba</th><th>Pin</th><th>Va a…</th><th>Pin</th></tr>{arr}</table>
<div class="box" style="margin-top:1.6mm"><b>Pistas del cuaderno:</b> {" · ".join(f"({i+1}) "+esc(p) for i,p in enumerate(D.PISTAS_OMEGA))} <br>
<b>Razonamiento:</b> rojo→amarillo (Sol) y azul→rojo (Marte). Quedan verde y amarillo arriba, verde y azul abajo; el verde no puede ir al verde → <b>verde→azul</b> y <b>amarillo→verde</b>. Solución única.</div>
</div><div style="max-width:62mm;margin:0 auto">{omega_sol_svg()}<div class="m" style="text-align:center;color:#4d6276;margin-top:.6mm">Solución (vista de frente). Fila de abajo: amarillo · azul · verde · rojo</div></div></div>
<table class="scr" style="margin-top:1.6mm"><tr><th>La pantalla de OMEGA dice…</th><th>Significa</th><th>Qué hacer</th></tr>
<tr><td class="m">ANTENA OMEGA / Poned 4 cables</td><td>Sin cables (listo para el siguiente equipo)</td><td>Entregar los 4 cables</td></tr>
<tr><td class="m">Cables: k/4 / Faltan cables</td><td>Hay menos de 4 cables puestos</td><td>Poner los que faltan</td></tr>
<tr><td class="m">CANALES OK: c/4 / Revisad pistas</td><td>4 cables, c de ellos bien (suena un aviso)</td><td>Releer las 3 pistas; si se atascan: «empezad por el rojo»</td></tr>
<tr><td class="m">CABLE MAL PUESTO</td><td>Cable entre dos bornas de la misma fila o dos cables en una borna</td><td>Cada cable: una de arriba con una de abajo</td></tr>
<tr><td class="m">ORDEN: ANTENA / NUMERO: 5</td><td>¡Resuelto! Suena la melodía. OMEGA no usa la radio: el equipo apunta el fragmento</td><td>Sello OMEGA. Al irse el equipo, quitar los 4 cables</td></tr></table>
<div class="ftr"><span>{D.ORG}</span><span>Chuleta del monitor · pág. 1/2</span></div></div>'''

def pagina2():
    mbs = "".join(f'<tr><td class="m">{a}</td><td>{esc(b)}</td><td class="m">{esc(c)}</td></tr>' for a, b, c in D.MICROBITS)
    return f'''<div class="pg"><div class="hdr"><b>{D.TITULO} · CHULETA DEL MONITOR</b><span>SI ALGO FALLA, MIRA AQUÍ</span></div>
<h2><i>4</i> CRONOGRAMA · {D.DURACION}</h2>
<table><tr><th>Min</th><th>Dónde</th><th>Qué pasa</th></tr>
<tr><td class="m">0–4</td><td>Open Lab</td><td>Alarma en la consola, historia, puestos, entrega de kits (brújula encendida, cuaderno, mapa, bolígrafo)</td></tr>
<tr><td class="m">4–26</td><td>Parque</td><td>6 balizas, unos 3–4 min cada una contando el camino</td></tr>
<tr><td class="m">26–31</td><td>Open Lab</td><td>Estación OMEGA (2 estaciones)</td></tr>
<tr><td class="m">31–38</td><td>Open Lab</td><td>Consola: nombre + nº de equipo, 7 líneas, compilar, mensaje y certificado</td></tr>
<tr><td class="m">38–40</td><td>Open Lab</td><td>Sellos, insignia y devolución de la brújula</td></tr></table>
<div class="box warn" style="margin-top:1.6mm"><b>Si se acaba el tiempo:</b> a los 25 min, el monitor de ruta envía al Open Lab a los equipos que vayan retrasados y les dicta los fragmentos que falten. Lo importante es que todos terminen en la consola.</div>
<h2><i>5</i> SI ALGO FALLA</h2>
<table><tr><th style="width:27%">Síntoma</th><th style="width:33%">Causa probable</th><th>Solución</th></tr>
<tr><td>Brújula: punto central parpadeando</td><td>No oye ninguna baliza (lejos o baliza apagada)</td><td>Acercarse al lugar; comprobar que la baliza tiene batería</td></tr>
<tr><td>Brújula: nunca se encienden las 25 luces</td><td>Señal más débil de lo calculado (gente, paredes)</td><td>Tocar el logo a 1 m: muestra letra y señal. Si da menos de −60, bajar UMBRAL_CERCA</td></tr>
<tr><td>Brújula muerta</td><td>Pilas</td><td>Cambiar pilas o usar MB-15 con el programa de ese equipo</td></tr>
<tr><td>Baliza: no se ve nada al pulsar</td><td>Batería USB apagada, contraste o dirección de la pantalla</td><td>Pulsar de nuevo; revisar batería; tornillo azul (contraste); dirección 39 ↔ 63</td></tr>
<tr><td>Baliza se apaga sola al rato</td><td>La batería USB se apaga con poco consumo</td><td>Activar su modo de baja corriente o cambiar de batería</td></tr>
<tr><td>OMEGA: siempre «CANALES OK: 0/4» aun bien conectado</td><td>Cables internos de las bornas cambiados</td><td>Revisar el cableado con la tabla 3 (pin S de cada borna)</td></tr>
<tr><td>OMEGA: «CABLE MAL PUESTO» sin cables</td><td>Dos cables internos tocándose</td><td>Revisar soldaduras y terminales dentro de la caja</td></tr>
<tr><td>Consola: «Iniciar sesión» no se activa</td><td>Falta el nombre o el número de equipo</td><td>Rellenar los dos campos</td></tr>
<tr><td>No celebra la brújula del equipo</td><td>Base sin conectar o número de equipo equivocado</td><td>Panel del monitor → «Conectar micro:bit base» → «Probar con las 6 brújulas»</td></tr>
<tr><td>La micro:bit se mueve en el satélite</td><td>Placa sin encajar a presión</td><td>Empujarla hasta el fondo: entra a presión entre los 6 nervios del marco; después cerrar la tapa</td></tr></table>
<div class="g2" style="margin-top:2mm"><div>
<h2 style="margin-top:0"><i>6</i> CONSOLA DE CONTROL DE MISIÓN</h2>
<div class="box"><b>Panel del monitor:</b> <span class="m">Ctrl + Mayús + M</span> o triple clic en «ESA». Sirve para: nueva misión, sonido, demo, conectar la base y ver la solución.<br>
<b>Entre equipos:</b> «Nueva misión». Cada equipo elige su número (1–6): así solo celebra su brújula.<br>
<b>Base (opcional):</b> MB-16 por USB; Chrome o Edge de escritorio (Web Serial).</div>
<h2><i>7</i> RADIO Y PANTALLAS</h2>
<div class="box m" style="font-size:7.6pt">Grupo {D.RADIO["grupo"]} · banda {D.RADIO["banda"]} · potencia {D.RADIO["potencia"]}<br>
Brújula: «aquí» con señal &gt; {D.RADIO["cerca"]} · guarda con &gt; {D.RADIO["guardar"]}<br>
B:&lt;letra&gt; latido · C:&lt;letra&gt;:&lt;orden&gt;:&lt;nº&gt; fragmento<br>
OK:&lt;equipo&gt; y M:&lt;equipo&gt;:&lt;texto&gt; desde la base<br>
LCD I2C: dirección 39 (0x27), alternativa 63 (0x3F)</div>
</div><div>
<h2 style="margin-top:0"><i>8</i> LAS 16 MICRO:BIT</h2>
<table><tr><th>N.º</th><th>Función</th><th>Programa</th></tr>{mbs}</table>
<h2><i>9</i> COMPROBACIONES</h2>
<div class="box ok"><b>30 min antes:</b> pulsar cada baliza y ver la pantalla · encender las 6 brújulas (EQ1…EQ6) · OMEGA sin cables · consola en «Nueva misión» · kits, sellos e insignias.<br>
<b>Entre equipos:</b> quitar los cables de OMEGA · «Nueva misión» · recoger brújula y comprobar pilas.<br>
<b>Al terminar:</b> apagar brújulas y balizas · recoger cajas · cargar baterías.</div>
</div></div>
<div class="ftr"><span>{D.ORG}</span><span>Chuleta del monitor · pág. 2/2</span></div></div>'''

doc = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{pagina1()}{pagina2()}</body></html>'
open('/home/claude/docs/chuleta.html', 'w').write(doc)
print("ok")

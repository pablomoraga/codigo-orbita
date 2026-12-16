# -*- coding: utf-8 -*-
# Cuaderno de misión de cada equipo (4 páginas A4 por equipo) → HTML → PDF
import datos as D, html

def esc(s): return html.escape(s, quote=False)

def parche(n, size=150):
    # Insignia de misión dibujada (círculo, Tierra, órbita y silueta sencilla de la estación)
    return f'''<svg viewBox="0 0 200 200" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <path id="arcTop{n}" d="M 30 100 A 70 70 0 0 1 170 100"/>
  <path id="arcBot{n}" d="M 22 100 A 78 78 0 0 0 178 100"/>
  <clipPath id="cl{n}"><circle cx="100" cy="100" r="62"/></clipPath>
 </defs>
 <circle cx="100" cy="100" r="96" fill="#0b1d3a"/>
 <circle cx="100" cy="100" r="90" fill="none" stroke="#35c4f0" stroke-width="2"/>
 <circle cx="100" cy="100" r="62" fill="#08142a"/>
 <g clip-path="url(#cl{n})">
  <circle cx="100" cy="178" r="70" fill="#1e6fd9"/>
  <path d="M60 128 q14 -8 26 -2 q10 6 22 0 q10 -5 22 2 l0 30 l-70 0z" fill="#1f9d55" opacity=".85"/>
  <circle cx="58" cy="60" r="1.3" fill="#fff"/><circle cx="140" cy="52" r="1.6" fill="#fff"/>
  <circle cx="120" cy="80" r="1" fill="#fff"/><circle cx="72" cy="88" r="1" fill="#fff"/>
  <circle cx="150" cy="96" r="1.2" fill="#fff"/>
 </g>
 <ellipse cx="100" cy="104" rx="70" ry="22" fill="none" stroke="#ffb02e" stroke-width="2.2" transform="rotate(-14 100 104)"/>
 <g transform="translate(100 78) rotate(-14)">
  <rect x="-24" y="-1.6" width="48" height="3.2" fill="#d5e1ec"/>
  <rect x="-5" y="-4" width="10" height="8" rx="1.5" fill="#d5e1ec"/>
  <g fill="#35c4f0" stroke="#d5e1ec" stroke-width=".6">
   <rect x="-24" y="-13" width="7" height="10"/><rect x="-24" y="3" width="7" height="10"/>
   <rect x="-15" y="-13" width="7" height="10"/><rect x="-15" y="3" width="7" height="10"/>
   <rect x="8" y="-13" width="7" height="10"/><rect x="8" y="3" width="7" height="10"/>
   <rect x="17" y="-13" width="7" height="10"/><rect x="17" y="3" width="7" height="10"/>
  </g>
 </g>
 <text font-family="Poppins" font-weight="700" font-size="15" fill="#ffffff" letter-spacing="3">
  <textPath href="#arcTop{n}" startOffset="50%" text-anchor="middle">CÓDIGO ÓRBITA</textPath></text>
 <text font-family="DejaVu Sans Mono" font-weight="700" font-size="11" fill="#35c4f0" letter-spacing="2">
  <textPath href="#arcBot{n}" startOffset="50%" text-anchor="middle">EQUIPO DE RESCATE {n}</textPath></text>
 <text x="100" y="128" font-family="Poppins" font-weight="700" font-size="36" fill="#ffffff" text-anchor="middle">{n}</text>
</svg>'''

def cajas(n, cls="cj"):
    return '<span class="%s">%s</span>' % (cls, "".join("<i></i>" for _ in range(n)))

def matriz(filas, todas=False):
    cells = []
    for y in range(5):
        for x in range(5):
            on = todas or (4 - y) < filas
            cells.append(f'<rect x="{x*9+1}" y="{y*9+1}" width="7" height="7" rx="1.5" fill="{"#ff3b3b" if on else "#2a3b50"}"/>')
    extra = ''
    if todas:
        extra = ('<g stroke="#ffb02e" stroke-width="1.6" stroke-linecap="round">'
                 '<line x1="-6" y1="-4" x2="-1" y2="1"/><line x1="52" y1="-4" x2="47" y2="1"/>'
                 '<line x1="-6" y1="50" x2="-1" y2="45"/><line x1="52" y1="50" x2="47" y2="45"/></g>')
    return f'<svg viewBox="-8 -8 62 62" width="62" height="62"><rect x="-1" y="-1" width="48" height="48" rx="4" fill="#0b1d3a"/>{"".join(cells)}{extra}</svg>'

def cabecera(n, pag, titulo):
    return f'''<div class="hdr"><div class="hl"><b>{D.TITULO}</b><span>CUADERNO DE MISIÓN</span></div>
<div class="hc">{titulo}</div><div class="hr"><span>EQUIPO</span><b>{n}</b><span>PÁG. {pag}/4</span></div></div>'''

def pie():
    return '<div class="ftr"><span>Club Robótica Granada · ESERO Spain · ESA · Parque de las Ciencias</span><span>DOCUMENTO DE VUELO · NO LO PERDÁIS</span></div>'

def bloque_baliza(k, letra):
    b = D.BALIZAS[letra]
    return f'''<div class="bal">
 <div class="bnum"><small>BALIZA</small><b>{k}</b><span>de 6</span></div>
 <div class="bbody">
  <div class="btit"><span class="gr">{b["griego"]}</span> RADIOBALIZA {b["nombre"]}</div>
  <div class="tx"><span class="tl">TRANSMISIÓN EEI › TIERRA</span>{esc(b["transmision"])}</div>
  <div class="pi"><span class="tl">PISTA PARA ENCONTRARLA</span>{esc(b["pista"])}</div>
  <div class="campos"><div><label>ORDEN</label>{cajas(10)}</div><div><label>NÚMERO</label>{cajas(3)}</div></div>
  <div class="dato">🛰 <b>Dato espacial:</b> {esc(b["dato"])}</div>
  <div class="ad">Solo para el adulto, si os atascáis: {esc(b["lugar"])}.</div>
 </div>
 <div class="sello"><span>SELLO</span></div>
</div>'''

CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:"Poppins","DejaVu Sans",sans-serif;color:#13233a;font-size:9.2pt}
.pg{width:210mm;height:297mm;padding:9mm 11mm 8mm;position:relative;page-break-after:always;overflow:hidden;
 background:#fff;background-image:linear-gradient(#eef3f9 1px,transparent 1px),linear-gradient(90deg,#eef3f9 1px,transparent 1px);background-size:6mm 6mm}
.hdr{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;background:#0b1d3a;color:#fff;border-radius:3mm;padding:2.6mm 4mm;border-bottom:1.2mm solid #35c4f0}
.hl b{display:block;font-size:13pt;letter-spacing:.18em;font-weight:700}.hl span{font-family:"DejaVu Sans Mono";font-size:7pt;letter-spacing:.2em;color:#9fd8f2}
.hc{text-align:center;font-family:"DejaVu Sans Mono";font-size:8.5pt;letter-spacing:.18em;color:#d5e1ec}
.hr{text-align:right;font-family:"DejaVu Sans Mono";font-size:7pt;letter-spacing:.15em;color:#9fd8f2;line-height:1.1}
.hr b{display:block;font-family:"Poppins";font-size:20pt;color:#fff;letter-spacing:0}
.ftr{position:absolute;left:11mm;right:11mm;bottom:5mm;display:flex;justify-content:space-between;font-family:"DejaVu Sans Mono";font-size:6.2pt;color:#6d8097;letter-spacing:.06em;border-top:.3mm solid #c9d6e4;padding-top:1.4mm}
h2{font-size:11pt;margin:4mm 0 1.8mm;color:#0b1d3a;letter-spacing:.05em;display:flex;align-items:center;gap:2mm}
h2:before{content:"";width:2.4mm;height:5mm;background:#35c4f0;border-radius:.6mm}
.tl{display:block;font-family:"DejaVu Sans Mono";font-size:6.8pt;letter-spacing:.16em;color:#1e6fd9;margin-bottom:.6mm;font-weight:700}
.panel{background:#fff;border:.35mm solid #b8c9dc;border-radius:2.5mm;padding:3mm 4mm}
.dark{background:#0b1d3a;color:#e6eef7;border:none}
.dark .tl{color:#35c4f0}
p{margin:0 0 1.3mm;line-height:1.4}
/* portada */
.cover{display:grid;grid-template-columns:43mm 1fr;gap:5mm;align-items:center;margin-top:3mm}
.cover h1{font-size:25pt;margin:0;letter-spacing:.1em;color:#0b1d3a;line-height:1.05}
.cover .sub{font-family:"DejaVu Sans Mono";font-size:8.5pt;letter-spacing:.2em;color:#1e6fd9;margin:1mm 0 3mm}
.lin{display:flex;align-items:flex-end;gap:2mm;margin:1.6mm 0;font-size:9pt}
.lin label{white-space:nowrap;font-family:"DejaVu Sans Mono";font-size:7pt;letter-spacing:.12em;color:#4d6276}
.lin i{flex:1;border-bottom:.35mm dotted #7a8ea3;height:5mm}
.alert{display:flex;gap:3mm;align-items:center;background:#fff1f2;border:.4mm solid #ff4d5e;color:#a1142a;border-radius:2mm;padding:2mm 3mm;font-family:"DejaVu Sans Mono";font-size:8pt;letter-spacing:.06em;margin:3mm 0}
.alert b{font-size:12pt}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.kit li{list-style:none;margin:.9mm 0}.kit{margin:0;padding:0}
.kit li:before{content:"☐ ";font-size:11pt;color:#1e6fd9}
.rol{display:grid;grid-template-columns:1fr 1fr;gap:1mm 4mm;font-size:8.6pt}.rol b{color:#0b1d3a;margin-right:1mm}
.kitl{font-family:"DejaVu Sans Mono";font-size:7pt;letter-spacing:.08em;color:#4d6276;margin:1.6mm 0}.kitl span{margin-left:3mm;color:#13233a;font-family:Poppins;font-size:8.4pt;letter-spacing:0}
.roles td{padding:1.2mm 1.5mm;vertical-align:top;border-bottom:.3mm dashed #c9d6e4;font-size:8.8pt}
.roles td:first-child{font-weight:700;white-space:nowrap;color:#0b1d3a}
table{border-collapse:collapse;width:100%}
.fases{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;margin-top:1mm}
.fases div{background:#eef5fc;border:.3mm solid #cfe0f0;border-radius:2mm;padding:1.8mm 2mm;font-size:8pt;line-height:1.3}
.fases b{display:block;font-family:"DejaVu Sans Mono";font-size:7pt;color:#1e6fd9;letter-spacing:.1em}
/* brújula */
.bru{display:grid;grid-template-columns:1fr 70mm;gap:4mm;align-items:start}
.leds{display:flex;gap:3mm;justify-content:space-between;text-align:center;font-size:7.6pt;font-family:"DejaVu Sans Mono";color:#c9d6e4}
.leds div{display:flex;flex-direction:column;align-items:center;gap:.5mm}
.steps{margin:0;padding-left:5mm}.steps li{margin:.7mm 0;line-height:1.38}
/* balizas */
.bal{display:grid;grid-template-columns:14mm 1fr 19mm;gap:3mm;background:#fff;border:.35mm solid #b8c9dc;border-left:1.6mm solid #0b1d3a;border-radius:2.5mm;padding:2.2mm 3mm;margin:2.2mm 0}
.bnum{text-align:center;font-family:"DejaVu Sans Mono";color:#4d6276;font-size:6.5pt;letter-spacing:.1em}
.bnum b{display:block;font-family:"Poppins";font-size:26pt;line-height:1;color:#0b1d3a}
.btit{font-weight:700;font-size:11pt;letter-spacing:.06em;color:#0b1d3a;margin-bottom:1mm}
.btit .gr{display:inline-block;width:6.4mm;height:6.4mm;line-height:6.4mm;text-align:center;border-radius:50%;background:#35c4f0;color:#0b1d3a;font-size:10pt;margin-right:1mm}
.tx{background:#0b1d3a;color:#d5e1ec;border-radius:1.6mm;padding:1.4mm 2.4mm;font-size:8.2pt;line-height:1.35;margin-bottom:1.4mm;font-style:italic}
.tx .tl{color:#35c4f0;font-style:normal}
.pi{font-size:9pt;line-height:1.38;margin-bottom:1.4mm}
.campos{display:flex;gap:5mm;align-items:center;margin:.8mm 0 1.3mm}
.campos label,.cl label{font-family:"DejaVu Sans Mono";font-size:7pt;letter-spacing:.14em;color:#4d6276;margin-right:1.5mm}
.cj{display:inline-flex;vertical-align:middle}.cj i{display:inline-block;width:5.6mm;height:7mm;border:.35mm solid #7a8ea3;border-right:none;background:#fff}
.cj i:last-child{border-right:.35mm solid #7a8ea3}
.dato{font-size:7.6pt;color:#334a63;background:#fff8e6;border-radius:1.4mm;padding:1mm 2mm;line-height:1.3}
.ad{font-size:6.6pt;color:#8b9cae;margin-top:.9mm}
.sello{align-self:center;width:19mm;height:19mm;border:.5mm dashed #9aa9b8;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:"DejaVu Sans Mono";font-size:6.5pt;color:#9aa9b8;letter-spacing:.1em}
.rumbo{display:flex;align-items:center;gap:3mm;background:#0b1d3a;color:#fff;border-radius:2.5mm;padding:3mm 4mm;margin-top:3mm;font-size:10pt}
.rumbo b{font-size:16pt;color:#35c4f0}
/* OMEGA */
.om{display:grid;grid-template-columns:1fr 66mm;gap:4mm}
.pist{margin:1mm 0 0;padding:0;list-style:none;counter-reset:p}
.pist li{counter-increment:p;margin:1.2mm 0;padding-left:8mm;position:relative;font-size:9.6pt;font-weight:600}
.pist li:before{content:counter(p);position:absolute;left:0;top:-.2mm;width:5.6mm;height:5.6mm;border-radius:50%;background:#ffb02e;color:#0b1d3a;text-align:center;font-size:8.5pt;line-height:5.6mm}
.pant{font-family:"DejaVu Sans Mono";font-size:8pt;background:#103a1c;color:#b6f5c4;border-radius:1.6mm;padding:1.6mm 2.4mm;margin-top:2mm;line-height:1.45}
.manual{margin:0;padding-left:5mm}.manual li{margin:.4mm 0;font-size:8.7pt;line-height:1.33}
.code{background:#0b1d3a;border-radius:2.5mm;padding:3mm 4mm;color:#d5e1ec;font-family:"DejaVu Sans Mono";font-size:10pt}
.cl{display:flex;align-items:center;gap:1.4mm;margin:1.25mm 0}
.cl .kw{color:#35c4f0}.cl .cm{color:#7a8ea3;font-size:7.4pt;margin-left:1.5mm;white-space:nowrap}
.code .cj i{background:#fff;border-color:#9fb4ca;height:6.4mm;width:4.6mm}
.code .cj i:last-child{border-right-color:#9fb4ca}
.code .c0{color:#7a8ea3;font-size:8pt}
.sellos{display:flex;gap:5mm;justify-content:space-around;margin-top:3mm}
.sellos .sello{width:24mm;height:24mm;font-size:7pt;text-align:center;line-height:1.3}
'''

def omega_svg():
    w, h = 240, 150
    xs = [40, 93, 147, 200]
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">',
         f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="10" fill="#0b1d3a"/>',
         '<text x="120" y="22" fill="#9fd8f2" font-family="DejaVu Sans Mono" font-size="9" text-anchor="middle" letter-spacing="2">DEL ORDENADOR (ARRIBA)</text>',
         '<text x="120" y="140" fill="#9fd8f2" font-family="DejaVu Sans Mono" font-size="9" text-anchor="middle" letter-spacing="2">HACIA LA ANTENA (ABAJO)</text>']
    for x, (c, _) in zip(xs, D.ARRIBA):
        s.append(f'<circle cx="{x}" cy="42" r="11" fill="{D.COLOR_HEX[c]}" stroke="#fff" stroke-width="2"/><circle cx="{x}" cy="42" r="3.5" fill="#0b1d3a"/>')
    for x, (c, _) in zip(xs, D.ABAJO):
        s.append(f'<circle cx="{x}" cy="112" r="11" fill="{D.COLOR_HEX[c]}" stroke="#fff" stroke-width="2"/><circle cx="{x}" cy="112" r="3.5" fill="#0b1d3a"/>')
    s.append('<text x="120" y="80" fill="#4d6276" font-family="DejaVu Sans Mono" font-size="8.5" text-anchor="middle">dibujad aquí los 4 cables</text>')
    s.append('</svg>')
    return "".join(s)

def cuaderno(n):
    r = D.ruta(n)
    inicio = D.BALIZAS[r[0]]["nombre"]
    P = []
    # ---------- PÁGINA 1: portada e informe de situación ----------
    P.append(f'''<div class="pg">{cabecera(n,1,"INFORME DE SITUACIÓN")}
<div class="cover"><div>{parche(n,150)}</div>
<div><h1>CÓDIGO<br>ÓRBITA</h1><div class="sub">MISIÓN DE RESCATE · ESTACIÓN ESPACIAL INTERNACIONAL</div>
 <div class="lin"><label>NOMBRE DEL EQUIPO</label><i></i></div>
 <div class="lin"><label>TRIPULACIÓN</label><i></i></div>
 <div class="lin"><label></label><i></i></div>
 <div class="lin"><label>ADULTO RESPONSABLE</label><i></i></div>
 <div class="kitl">EQUIPO: <span>☐ brújula</span><span>☐ cuaderno</span><span>☐ mapa del Parque</span><span>☐ bolígrafo</span></div>
 <div class="lin"><label>HORA DE DESPEGUE</label><i style="flex:.35"></i><label style="margin-left:4mm">BRÚJULA</label><b style="font-family:DejaVu Sans Mono">{D.mb_brujula(n)}</b></div>
</div></div>
<div class="alert"><b>⚠</b><span>ALERTA · EEI FUERA DE ÓRBITA · PROGRAMA DE CONTROL DAÑADO · 7 FRAGMENTOS DISPERSOS</span></div>
<div class="panel dark"><span class="tl">MENSAJE DE CONTROL DE MISIÓN</span>
<p>La <b>Estación Espacial Internacional (EEI)</b> es el laboratorio más grande que hemos construido fuera de la Tierra. Vuela a unos 400 kilómetros de altura, a unos 28 000 km/h, y da una vuelta completa a nuestro planeta cada hora y media. Dentro viven y trabajan astronautas de varios países.</p>
<p>Hace unos minutos, una <b>tormenta solar</b> —una gigantesca nube de partículas lanzada por el Sol— ha alcanzado la estación y ha borrado el programa que controla su órbita. Sin él, la EEI va perdiendo altura poco a poco.</p>
<p>Antes de quedarse a oscuras, la tripulación hizo algo muy inteligente: <b>dividió el programa de rescate en 7 fragmentos</b> y los envió a la Tierra por radio. Seis llegaron a <b>6 radiobalizas de emergencia</b> repartidas por el Parque de las Ciencias. El séptimo quedó atrapado en la <b>estación terrena OMEGA</b>, en el Open Lab, porque su antena se ha desconectado.</p>
<p style="margin:0"><b>Vuestra misión:</b> encontrar las 6 radiobalizas, reparar la antena de OMEGA y enviar el programa completo desde la consola de Control de Misión. Empezáis por la <b>baliza {inicio}</b>. ¡La tripulación cuenta con vosotros!</p>
</div>
<div class="bru" style="margin-top:3mm"><div class="panel"><span class="tl">VUESTRA BRÚJULA DE RADIO</span>
<p>No señala el norte: es un <b>receptor de radio</b>. Cada baliza lanza una señal invisible cada segundo, como un faro de ondas de radio. Cuanto más cerca, <b>más filas de luces</b>.</p>
<ol class="steps"><li>Al encenderla muestra <b>EQ{n}</b>: es la vuestra.</li>
<li>Caminad despacio mirando las luces: si suben, vais bien; si bajan, os alejáis.</li>
<li>Cuando <b>parpadean las 25 luces a la vez</b>, la baliza está a menos de un metro.</li>
<li>Pulsad su <b>botón grande</b>: la pantalla muestra el fragmento 20 segundos (si se apaga, volved a pulsar).</li>
<li>Escribid la <b>ORDEN</b> y el <b>NÚMERO</b> en el cuaderno, una letra en cada casilla.</li></ol>
<p style="margin:1mm 0 0;font-size:8pt;color:#4d6276"><b>Extra:</b> si la brújula está pegada a la baliza al pulsar, también guarda el fragmento; con el botón <b>B</b> los repasáis. Lo que vale es lo escrito aquí.</p>
</div>
<div class="panel dark"><span class="tl">CÓMO LEER LAS LUCES</span>
<div class="leds"><div>{matriz(1)}<span>LEJOS</span></div><div>{matriz(3)}<span>CERCA</span></div><div>{matriz(5,True)}<span>¡AQUÍ!</span></div></div>
<p style="font-size:7.8pt;margin:2mm 0 0;color:#c9d6e4">Un punto parpadeando en el centro: no oye ninguna baliza. Id hacia el lugar de la siguiente pista.</p></div></div>
<div class="panel" style="margin-top:2.6mm"><span class="tl">PUESTOS A BORDO · TURNAOS EN CADA BALIZA</span>
<div class="rol"><div><b>📡 Radar</b> lleva la brújula y guía</div><div><b>✍ Comandante</b> anota los fragmentos</div>
<div><b>🔧 Ingeniería</b> conecta los cables de OMEGA</div><div><b>⌨ Comunicaciones</b> escribe en la consola</div></div></div>
{pie()}</div>''')
    # ---------- PÁGINA 2: brújula + balizas 1-3 ----------
    P.append(f'''<div class="pg">{cabecera(n,2,"RASTREO DE RADIOBALIZAS · 1")}
<div class="panel" style="margin-top:2.6mm;font-size:8.5pt;line-height:1.4"><span class="tl">NORMAS DE VUELO · DURACIÓN DE LA MISIÓN {D.DURACION}</span>Seguid las balizas <b>en este orden</b>: leed la transmisión, resolved la pista, buscad el lugar con la brújula, pulsad el botón y apuntad el fragmento (si hay un monitor, pedidle el sello). Caminad sin correr y siempre con vuestro adulto · De las balizas solo se toca el botón grande · Hablad bajito: el museo es de todos.</div>
<h2>VUESTRA RUTA · EMPEZÁIS EN {inicio}</h2>
{"".join(bloque_baliza(k+1, r[k]) for k in range(3))}
{pie()}</div>''')
    # ---------- PÁGINA 3: balizas 4-6 ----------
    P.append(f'''<div class="pg">{cabecera(n,3,"RASTREO DE RADIOBALIZAS · 2")}
<h2>SEGUID LA RUTA</h2>
{"".join(bloque_baliza(k+1, r[k]) for k in range(3,6))}
<div class="rumbo"><b>➜</b><div><b style="font-size:11pt;color:#fff">¡6 fragmentos recuperados!</b><br>Volved al <b>Open Lab</b>: la estación terrena OMEGA os espera para reparar su antena. Hora de llegada: ________</div></div>
{pie()}</div>''')
    # ---------- PÁGINA 4: OMEGA + Control de Misión ----------
    lines = "".join(f'<div class="cl"><span class="kw">eei.</span>{cajas(10)}<span>(</span>{cajas(3)}<span>);</span><span class="cm">// paso {i}</span></div>' for i in range(1,8))
    P.append(f'''<div class="pg">{cabecera(n,4,"ESTACIÓN OMEGA · CONTROL DE MISIÓN")}
<h2>ESTACIÓN TERRENA OMEGA · REPARAR LA ANTENA</h2>
<div class="om"><div class="panel">
<p>El séptimo fragmento está atrapado en OMEGA porque <b>su antena se ha desconectado</b>. Arriba hay 4 bornas de colores que salen del ordenador; abajo, otras 4 que van a la antena. Con los <b>4 cables</b>, unid cada borna de arriba con una de abajo siguiendo el protocolo:</p>
<span class="tl" style="margin-top:2mm">PROTOCOLO DE RECONEXIÓN DE LA ANTENA</span>
<ol class="pist">{"".join("<li>"+esc(p)+"</li>" for p in D.PISTAS_OMEGA)}</ol>
<div class="pant">PANTALLA DE OMEGA › «CANALES OK: 2/4» = 2 cables bien y 2 mal.<br>Con los 4 canales bien aparecerá el último fragmento.</div>
<div class="campos" style="margin-top:2.4mm"><div><label>ORDEN</label>{cajas(10)}</div><div><label>NÚMERO</label>{cajas(3)}</div></div>
</div><div>{omega_svg()}</div></div>
<h2>CONTROL DE MISIÓN · PROGRAMA DE RESCATE</h2>
<div class="grid2" style="grid-template-columns:72mm 1fr">
<div class="panel"><span class="tl">MANUAL DE VUELO · ORDEN DE EJECUCIÓN</span>
<ol class="manual">{"".join("<li>"+esc(m)+"</li>" for m in D.MANUAL)}</ol>
<p style="font-size:8pt;color:#4d6276;margin:1.6mm 0 0">Pensad qué fragmento corresponde a cada paso y copiadlo en su línea.</p></div>
<div class="code"><div class="c0">// PROGRAMA DE RECUPERACIÓN ORBITAL · EQUIPO {n}</div>{lines}<div class="c0">mision.transmitir();</div></div>
</div>
<div class="panel" style="margin-top:3mm"><span class="tl">EN LA CONSOLA</span>
<p style="margin:0">Escribid vuestro <b>nombre de equipo</b> y elegid el <b>Equipo {n}</b>. Copiad las 7 líneas, pulsad «Compilar y transmitir»… y ¡a ver si la EEI vuelve a su órbita! Al final, enviad un mensaje a la tripulación:</p>
<div class="lin"><label>MENSAJE</label><i></i></div></div>
<div class="sellos"><div class="sello">ANTENA<br>OMEGA</div><div class="sello">CONTROL DE<br>MISIÓN</div><div class="sello">MISIÓN<br>CUMPLIDA</div></div>
{pie()}</div>''')
    return "".join(P)

doc = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + \
      "".join(cuaderno(n) for n in range(1, D.MAX_EQUIPOS + 1)) + '</body></html>'
open('/home/claude/docs/cuaderno.html', 'w').write(doc)
print("ok")

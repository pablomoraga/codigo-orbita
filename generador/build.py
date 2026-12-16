# -*- coding: utf-8 -*-
"""Genera la web estática de «Código Órbita» en _salida/web.
Uso:  python generador/build.py
Todo el contenido está en este archivo; los datos del taller (balizas, rutas, soluciones) en datos.py.
"""
import os, shutil, html, re
from datos import (BALIZAS, CIRCUITO, ruta, OMEGA, MANUAL, solucion, ARRIBA, ABAJO, SOL_OMEGA, PISTAS_OMEGA,
                   MICROBITS, mb_brujula, RADIO, DURACION, MAX_EQUIPOS)
import svg
from svg import icon

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, '..', '_salida', 'web')
e = html.escape
CLUB = 'Club Robótica Granada'
CLUB_URL = 'https://pablomoraga.github.io/'
REPO = 'https://github.com/pablomoraga/codigo-orbita'
DL = 'descargas/'
SIM = 'simulador/'

# ------------------------------------------------------------------ utilidades
def P(*ps): return ''.join('<p>%s</p>' % p for p in ps)
def ul(items): return '<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
def ol(items): return '<ol class="pasos">' + ''.join('<li>%s</li>' % i for i in items) + '</ol>'
def h2(t, id=None): return '<h2 id="%s">%s</h2>' % (id or slug(t), t)
def h3(t): return '<h3>%s</h3>' % t
def slug(t):
    t = re.sub('<[^>]+>', '', t).lower()
    for a, b in zip('áéíóúñü', 'aeiounu'): t = t.replace(a, b)
    return re.sub('[^a-z0-9]+', '-', t).strip('-')
def tabla(head, rows):
    return ('<div class="tabla-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' %
            (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))
CAJAS = {'idea': 'Idea', 'ojo': 'Atención', 'monitor': 'Para el equipo de monitores', 'sabias': '¿Sabías que…?', 'material': 'Necesitas'}
def caja(kind, inner, title=None):
    return '<div class="caja caja-%s"><p class="caja-t">%s<span>%s</span></p>%s</div>' % (kind, icon(kind, 20), e(title or CAJAS[kind]), inner)
def fig(src, alt, pie='', cls='lamina'):
    return '<figure class="%s"><img src="%s" alt="%s" loading="lazy">%s</figure>' % (cls, src, e(alt), ('<figcaption>%s</figcaption>' % pie) if pie else '')
def figsvg(s, pie='', oscura=True):
    return '<figure class="lamina%s">%s%s</figure>' % (' oscura' if oscura else '', s, ('<figcaption>%s</figcaption>' % pie) if pie else '')
def lcd(l1, l2=''): return '<span class="lcd">%s\n%s</span>' % (e(l1.ljust(16)), e(l2.ljust(16)))
def dl(path, titulo, desc=''):
    ext = path.rsplit('.', 1)[-1].lower()
    tam = ''
    full = os.path.join(AQUI, 'estaticos', path)
    if os.path.exists(full):
        b = os.path.getsize(full)
        tam = ' · %.1f MB' % (b / 1e6) if b > 1e6 else ' · %d kB' % max(1, b // 1000)
    return '<a class="dl" href="%s" download><span class="ext %s">%s</span><span><b>%s</b><small>%s%s</small></span></a>' % (
        path, ext, ext.upper(), e(titulo), e(desc), tam)
def code(src):
    x = e(src)
    x = re.sub(r'(//[^\n]*)', r'<span class="c">\1</span>', x)
    x = re.sub(r'\b(eei|mision)\b', r'<span class="kw">\1</span>', x)
    x = re.sub(r'\((\d+)\)', r'(<span class="n">\1</span>)', x)
    return '<pre class="code"><code>%s</code></pre>' % x

# ------------------------------------------------------------------ páginas
SECCIONES = [  # (archivo, número, título corto, icono, descripción)
 ('mision.html', '01', 'La misión', 'historia', 'La historia que se cuenta: la EEI ha perdido su órbita y hay que reunir 7 fragmentos de programa.'),
 ('funcionamiento.html', '02', 'Cómo funciona', 'flujo', 'Las fases del taller, el circuito de balizas y el cronograma de 30–40 minutos.'),
 ('balizas.html', '03', 'Las balizas', 'baliza', 'Las 6 radiobalizas: dónde están en el Parque, qué muestran y cómo se montan.'),
 ('brujula.html', '04', 'La brújula', 'brujula', 'El receptor de radio de cada equipo, dentro de un mini satélite impreso en 3D.'),
 ('omega.html', '05', 'Estación OMEGA', 'antena', 'El reto de la antena: 8 bornas, 4 cables y 3 pistas. Cómo detecta la micro:bit los cables.'),
 ('consola.html', '06', 'Consola de Control de Misión', 'consola', 'La web donde los equipos escriben el programa y devuelven la EEI a su órbita.'),
 ('programas.html', '07', 'Programas micro:bit', 'chip', 'Las 16 micro:bit, sus archivos .hex, el código fuente y la radio.'),
 ('impresion-3d.html', '08', 'Impresión 3D', 'cubo', 'Bandejas de las balizas, carcasa de la brújula y tapas de OMEGA.'),
 ('sesion.html', '09', 'Organizar la sesión', 'equipo', 'Material por equipo, puestos, monitores, rutas, lista de comprobación y plan B.'),
 ('soluciones.html', '10', 'Soluciones para monitores', 'candado', 'Código final, solución de OMEGA y tabla rápida. No enseñar a los equipos.'),
 ('descargas.html', '11', 'Descargas', 'descarga', 'Cuadernos, chuleta, guía, infografías, programas, STL y el paquete completo.'),
]
CONTENIDO = {}

def pagina(archivo, cuerpo): CONTENIDO[archivo] = cuerpo

# =================================================================== 01 · LA MISIÓN
pagina('mision.html',
 '<p class="intro">«Código Órbita» es un taller de búsqueda por radio y programación para familias: cada equipo, con un adulto, '
 'recorre el Parque de las Ciencias de Granada con una brújula de radio, encuentra 6 balizas, repara una antena y escribe el programa '
 'que devuelve la Estación Espacial Internacional (EEI) a su órbita.</p>'
 '<div class="ficha"><span class="chip chip-b">%s %s</span><span class="chip">Hasta %d equipos</span><span class="chip">De 7 a 13 años con un adulto</span>'
 '<span class="chip">Parque de las Ciencias · Open Lab</span></div>' % (icon('reloj', 14), DURACION, MAX_EQUIPOS)
 + h2('La historia')
 + P('Una tormenta solar ha borrado el programa que controla la órbita de la EEI y la estación va perdiendo altura. Antes de quedarse a oscuras, '
     'la tripulación partió el programa de rescate en <b>7 fragmentos</b> y los envió por radio a la Tierra: <b>seis</b> llegaron a radiobalizas de '
     'emergencia repartidas por el Parque y <b>el séptimo</b> quedó atrapado en la estación OMEGA, porque su antena se ha desconectado.')
 + figsvg(svg.ventana(), 'La Luna y la Tierra vistas desde una ventana de la EEI. Ilustración propia.')
 + h2('Qué contar en el briefing (≈ 3 min)')
 + '<div class="cita"><p>«La Estación Espacial Internacional es el laboratorio más grande que hemos construido fuera de la Tierra. Vuela a unos 400 kilómetros de altura, '
   'a unos 28 000 km/h, y da una vuelta a la Tierra cada hora y media. Dentro viven astronautas de varios países.</p>'
   '<p>Hace unos minutos, una tormenta solar —una nube enorme de partículas lanzada por el Sol— ha borrado el programa que controla su órbita. Sin él, la estación va perdiendo altura.</p>'
   '<p>Antes de quedarse a oscuras, la tripulación partió el programa de rescate en 7 fragmentos y los envió por radio a la Tierra. Seis llegaron a <b>radiobalizas de emergencia</b> '
   'repartidas por el Parque, como las que llevan los barcos y los aviones para que los encuentren. El séptimo está atrapado aquí, en la estación OMEGA, porque su antena se ha desconectado.</p>'
   '<p>Cada equipo tiene una <b>brújula</b> que no señala el norte: es un <b>receptor de radio</b>. Cuanto más cerca de una baliza, más luces se encienden. Cuando parpadeen todas, '
   'estáis al lado: pulsad su botón y apuntad el fragmento en vuestro cuaderno. Después reparad la antena de OMEGA y enviad el programa desde la consola. La tripulación cuenta con vosotros.»</p></div>'
 + h2('Las piezas de la historia')
 + tabla(['En el taller', 'En la historia', 'En la realidad'], [
     ['Baliza (micro:bit, pantalla y pulsador en una caja)', 'Radiobaliza de emergencia con un fragmento', 'Barcos, aviones y montañeros llevan radiobalizas para que los localicen'],
     ['Brújula (micro:bit en un mini satélite)', 'Receptor de radio del equipo de rescate', 'Mide la intensidad de la señal, como en la «caza del zorro» de los radioaficionados'],
     ['Estación OMEGA (8 bornas y 4 cables)', 'La antena de la estación terrena', 'La micro:bit comprueba qué bornas están unidas (prueba de continuidad)'],
     ['Consola (página web)', 'Control de Misión', 'Telemetría calculada con datos reales de la órbita de la EEI']])
 + h2('Qué se aprende')
 + '<div class="tres"><div>%s<h3>Radio</h3><p>La señal se debilita con la distancia: la brújula convierte esa intensidad en un radar de luces.</p></div>'
   '<div>%s<h3>Programación</h3><p>Un programa es una lista de órdenes en un orden concreto. Si el orden falla, la estación no sube.</p></div>'
   '<div>%s<h3>Circuitos</h3><p>En OMEGA, un cable cierra un circuito y la micro:bit lo detecta. Deducción con pistas, sin adivinar.</p></div>'
   '<div>%s<h3>La EEI</h3><p>Cada baliza trae un dato real del espacio: altura, velocidad, ejercicio de los astronautas, trajes…</p></div></div>' % (
       icon('antena', 26), icon('consola', 26), icon('chip', 26), icon('globo', 26))
 + caja('sabias', P('La EEI vuela a unos 400 km de altura y a unos 28 000 km/h: por eso da unas 16 vueltas a la Tierra cada día. '
                    'Esos números reales son precisamente algunos de los fragmentos del programa (ALTITUD, VELOCIDAD, VUELTAS).'))
)

# =================================================================== 02 · CÓMO FUNCIONA
filas_rutas = [['%d' % n, mb_brujula(n), ' → '.join(BALIZAS[k]['nombre'] for k in ruta(n))] for n in range(1, MAX_EQUIPOS + 1)]
pagina('funcionamiento.html',
 '<p class="intro">Cinco fases encadenadas. Todo empieza y termina en el Open Lab; entre medias, los equipos recorren el Parque.</p>'
 + figsvg(svg.flujo(), 'Las cinco fases de la misión.')
 + h2('Paso a paso')
 + ol(['<b>Briefing en el Open Lab.</b> La consola muestra la alarma «fuera de órbita». El monitor cuenta la historia, reparte puestos y entrega a cada equipo su kit: cuaderno de misión, mapa, bolígrafo y brújula.',
       '<b>Búsqueda de las 6 balizas.</b> La brújula enciende más filas de luces cuanto más cerca está una baliza. A un metro parpadean los 25 LED. El equipo pulsa el botón grande de la baliza y la pantalla muestra una <b>orden</b> y un <b>número</b>, que apunta en el cuaderno.',
       '<b>Estación OMEGA.</b> De vuelta al Open Lab, el equipo conecta 4 cables en 8 bornas siguiendo 3 pistas. Cuando la antena queda bien conectada, la pantalla muestra el séptimo fragmento.',
       '<b>Consola de Control de Misión.</b> El equipo escribe los 7 fragmentos en el orden del <b>manual de vuelo</b> de su cuaderno y pulsa «Compilar y transmitir». Si algo falla, cada línea dice qué está mal.',
       '<b>¡EEI en órbita!</b> La estación vuelve a su órbita, el equipo envía un mensaje a la tripulación y recibe su certificado, sellos e insignia.'])
 + caja('idea', P('Las letras de las balizas (ALFA, BETA…) <b>no siguen</b> el orden del programa. Los equipos tienen que pensar qué fragmento va en cada paso leyendo el manual de vuelo: ahí está el reto de programación.'))
 + h2('Dónde estamos: el circuito por el Parque')
 + P('El taller se desarrolla en el <b>Parque de las Ciencias de Granada</b>. La base es el <b>Open Lab</b>, donde están las estaciones OMEGA y la consola. '
     'Las 6 balizas forman un circuito por distintos espacios del museo y <b>cada equipo empieza en una baliza distinta</b>, siempre en el mismo sentido, para no coincidir.')
 + figsvg(svg.circuito(), 'Esquema del circuito (no es un mapa a escala). «EQ n» indica dónde empieza el equipo n.')
 + tabla(['Equipo', 'Brújula', 'Recorrido'], filas_rutas)
 + P('Con menos equipos se usan los cuadernos 1, 2, 3… Lo normal es que no participen 6 a la vez.')
 + h2('Cronograma')
 + figsvg(svg.cronograma(), '', oscura=False)
 + tabla(['Minutos', 'Dónde', 'Qué pasa'], [
     ['0–4', 'Open Lab', 'Alarma en la consola, historia, puestos y entrega de kits'],
     ['4–26', 'Parque', '6 balizas, unos 3–4 min cada una contando el camino'],
     ['26–31', 'Open Lab', 'Estación OMEGA (2 estaciones)'],
     ['31–38', 'Open Lab', 'Consola: programa, la EEI vuelve a su órbita, mensaje y certificado'],
     ['38–40', 'Open Lab', 'Sellos, insignia y devolución de la brújula']])
 + caja('monitor', P('El tiempo es ajustado. <b>Salidas escalonadas de 1–2 min</b> evitan colas en OMEGA y en la consola. '
                     'A los 25 min, el monitor de ruta envía al Open Lab a los equipos retrasados y les dicta los fragmentos que falten.'))
)

# =================================================================== 03 · BALIZAS
tarjetas_balizas = ''
for k in CIRCUITO:
    b = BALIZAS[k]
    tarjetas_balizas += ('<article class="baliza"><div class="baliza-h"><span class="gr">%s</span><div><b>%s</b><span>%s · %s</span></div></div>'
                         '<div class="baliza-b"><p><span class="et">Dónde está</span>%s</p><p><span class="et">Transmisión de la tripulación</span><i>%s</i></p>'
                         '<p><span class="et">Pista del cuaderno</span>%s</p><p><span class="et">Dato espacial</span>%s</p></div></article>') % (
        b['griego'], b['nombre'], b['mb'], b['lugar_corto'], e(b['lugar']), e(b['transmision']), e(b['pista']), e(b['dato']))
pagina('balizas.html',
 '<p class="intro">Seis radiobalizas repartidas por el Parque de las Ciencias. Cada una guarda un fragmento del programa y emite un «latido» de radio cada segundo para que las brújulas la encuentren.</p>'
 + '<div class="galeria">' + fig('img/piezas/bandeja.jpg', 'Piezas impresas de la bandeja de una baliza', 'Bandeja impresa de cada baliza: marco de la LCD, marco de la ranura, anillo del pulsador y placa.')
 + fig('img/fotos/lcd-1602.jpg', 'Pantalla LCD 1602 con módulo I2C', 'La pantalla LCD 1602 con su módulo I2C (HW-61).')
 + fig('img/fotos/omega-bornas.jpg', 'Pulsador arcade y bornas', 'El pulsador arcade de la baliza, junto a las bornas de OMEGA.') + '</div>'
 + h2('Dónde están en el Parque')
 + '<div class="balizas">' + tarjetas_balizas + '</div>'
 + caja('ojo', ul(['<b>Sala Explora</b> es para niños de 3 a 10 años, con sesiones guiadas: la baliza va <b>en la entrada</b>, fuera de la sala.',
                   '<b>EXPLORA el Desván del Museo</b> tiene franjas horarias: mejor también en la entrada.',
                   '<b>Tocar el cielo</b> es una exposición temporal: comprobad que sigue abierta y en qué planta va la baliza.',
                   '<b>Torre de Observación</b>: fuera, junto a las máquinas; no hace falta subir. Es la única exterior: si llueve, el monitor da el fragmento en la puerta.']),
        'Cuidado con')
 + h3('Cómo colocarlas')
 + ul(['Acordad los puntos exactos con el personal del museo y apuntadlos en la chuleta del monitor.',
       'Entre 0,8 y 1,3 m de altura, sin bloquear el paso ni tocar módulos o vitrinas.',
       'Separadas al menos 12–15 m, o con una pared en medio, para que las brújulas no se confundan.'])
 + h2('Qué hace una baliza')
 + ol(['En reposo la pantalla está apagada y la baliza emite su latido de radio <code>B:&lt;letra&gt;</code> cada segundo.',
       'Al pulsar el botón grande aparece ' + lcd('BALIZA ALFA', 'Fragmento:') + ' con un pitido y la letra en la matriz de la micro:bit.',
       'A los 2,5 s muestra el fragmento durante 20 s, en dos líneas fijas: ' + lcd('ORDEN: IMPULSO', 'NUMERO: 3'),
       'También lo envía por radio (<code>C:A:IMPULSO:3</code>): solo lo guardan las brújulas que están pegadas a la baliza.'])
 + h2('Montaje y conexiones')
 + caja('material', ul(['Caja IKEA GLIS (tapa con ranura para la pantalla y agujero para el pulsador)', 'micro:bit V2 en shield Keyestudio V2',
                        'Pantalla LCD 1602 I2C (HW-61)', 'Pulsador arcade', 'Batería USB con modo de baja corriente', 'Piezas impresas de la bandeja (ver Impresión 3D)']))
 + figsvg(svg.conexiones_baliza(), 'Conexiones de la baliza: la pantalla al conector IIC y el pulsador al pin 1.')
 + tabla(['Elemento', 'Conexión', 'Notas'], [
     ['Pantalla LCD', 'Conector <b>IIC</b>: 20→SDA, 19→SCL, V2→VCC, G→GND', '<b>Puente V2 en 5V</b>. Dirección 39 (0x27); si no muestra nada, 63 (0x3F)'],
     ['Pulsador arcade', '<b>Pin 1</b>: COM a <code>S</code>, NO a <code>G</code>', 'NC no se usa. El pin usa su resistencia interna'],
     ['Alimentación', 'Batería USB', 'Con modo de baja corriente, o se apagará sola. Probadla 30 min antes']])
 + caja('sabias', P('Las radiobalizas de verdad funcionan igual: emiten una señal periódica y los equipos de rescate se orientan por su intensidad. '
                    'Las de los barcos y aviones, además, avisan por satélite.'))
)

# =================================================================== 04 · BRÚJULA
pagina('brujula.html',
 '<p class="intro">Cada equipo lleva una micro:bit dentro de un mini satélite impreso en 3D. No señala el norte: es un <b>receptor de radio</b> que mide lo fuerte que llega el latido de la baliza más cercana.</p>'
 + '<div class="galeria">' + fig('img/fotos/brujula-frontal.jpg', 'Frontal de la brújula con los botones A y B', 'Frontal: botón A cuadrado, B redondo y la matriz de LED.')
 + fig('img/fotos/brujula-tapa.jpg', 'Tapa de la brújula con el logo del Club Robótica Granada', 'Tapa trasera con el logo del Club Robótica Granada y «CÓDIGO ÓRBITA».')
 + fig('img/fotos/brujula-microbit.jpg', 'micro:bit encajada en el frontal', 'La micro:bit entra a presión en el marco del frontal.')
 + fig('img/fotos/brujula-portapilas.jpg', 'Portapilas en la cuna de la tapa', 'El portapilas va en la cuna de la tapa.') + '</div>'
 + h2('Cómo se lee el radar')
 + figsvg(svg.niveles(), 'De lejos a cerca: más filas encendidas. A unos 1 m parpadean los 25 LED.')
 + P('La brújula escucha los latidos de todas las balizas y se queda con la más fuerte (con una media suave para que el nivel no dé saltos). '
     'Convierte la señal en filas: de −95 (lejos, 1 fila) a −60 (cerca, 5 filas). Por encima de −60 parpadea entera: la baliza está ahí.')
 + h2('Botones')
 + tabla(['Acción', 'Qué hace'], [
     ['Al encender', 'Muestra <code>EQ1</code>, <code>EQ2</code>… el número de equipo'],
     ['<b>B</b>', 'Repasa los fragmentos guardados: cuántos y cuáles (complemento; se borran al apagar)'],
     ['<b>A + B</b>', 'Muestra el número de equipo'],
     ['Tocar el <b>logo</b>', 'Muestra la letra de la baliza más cercana y la señal, para calibrar'],
     ['Al terminar', 'Si la base está conectada, celebra con corazones y una melodía solo la brújula del equipo que ha validado, y muestra su mensaje']])
 + caja('idea', P('Los fragmentos se apuntan siempre en el <b>cuaderno</b>. Que la brújula los guarde es un complemento: si se apaga, no se pierde nada.'))
 + h2('La carcasa de mini satélite')
 + '<div class="galeria">' + fig('img/piezas/sat_frontal.jpg', 'Frontal del satélite', 'Frontal con paneles solares, antena y «esero».')
 + fig('img/piezas/sat_cuerpo.jpg', 'Cuerpo del satélite', 'Cuerpo: marco con 6 nervios laterales.')
 + fig('img/piezas/sat_tapa.jpg', 'Tapa del satélite', 'Tapa: igual para todos los equipos.') + '</div>'
 + ul(['<b>Cuerpo + tapa</b>, cerrados con 4 tornillos M3 × 10. La tapa lleva el logo del Club Robótica Granada y «CÓDIGO ÓRBITA» grabados.',
       'La micro:bit entra <b>a presión</b> en el marco del frontal, sujeta por 6 nervios laterales. Los botones A y B asoman 0,8 mm por sus huecos y se pulsan directamente.',
       'El portapilas va en la cuna de la tapa. La tapa tiene una llave: solo cierra con la antena hacia arriba.',
       'Antes de imprimir el cuerpo, imprimid <code>satelite_prueba.stl</code> para comprobar el ajuste con vuestra micro:bit.'])
 + P('Detalles de impresión en <a href="impresion-3d.html">Impresión 3D</a>.')
)

# =================================================================== 05 · OMEGA
pistas = ''.join('<li>%s</li>' % e(p) for p in PISTAS_OMEGA)
pagina('omega.html',
 '<p class="intro">El séptimo fragmento está en el Open Lab, atrapado en la estación OMEGA porque su antena se ha desconectado. '
 'Hay <b>2 estaciones iguales</b> para que no se formen colas. OMEGA no usa la radio: solo comprueba las conexiones.</p>'
 + '<div class="galeria">' + fig('img/piezas/omega_montaje.jpg', 'Tapas de OMEGA sobre la caja', 'Las dos tapas impresas sobre la caja estanca de 140 × 105 mm.')
 + fig('img/fotos/omega-caja.jpg', 'Caja estanca', 'La caja estanca que aloja la electrónica.')
 + fig('img/fotos/omega-bornas.jpg', 'Bornas de colores', 'Bornas de 4 colores, con terminal para soldar.') + '</div>'
 + h2('El reto de la antena')
 + P('El equipo recibe <b>4 cables</b> y debe unir cada borna de arriba con una de abajo. En el cuaderno tiene el protocolo de reparación:')
 + '<ol class="pasos">%s</ol>' % pistas
 + figsvg(svg.bornas(False), 'La consola de 8 bornas: 4 arriba y 4 abajo, cada una con su pin de la micro:bit.')
 + P('Con las tres pistas hay <b>una sola solución</b> (comprobado con las 24 combinaciones posibles). Hay que deducir, no probar al azar: '
     'los niños pueden preguntarse de qué color es el Sol y de qué color es Marte.')
 + h3('La pantalla hace de marcador')
 + tabla(['Situación', 'Pantalla'], [
     ['Sin cables', lcd('ANTENA OMEGA', 'Poned 4 cables')],
     ['Un cable une dos bornas de la misma fila, o una borna tiene dos cables', lcd('CABLE MAL PUESTO', 'Une arriba-abajo')],
     ['Faltan cables', lcd('Cables: 2/4', 'Faltan cables')],
     ['4 cables, no todos bien', lcd('CANALES OK: 2/4', 'Revisad pistas') + ' con pitido'],
     ['¡Resuelto!', lcd('ORDEN: ANTENA', 'NUMERO: 5') + ' y suena la melodía']])
 + P('El equipo apunta el fragmento en su cuaderno. Entre equipos se quitan los 4 cables y la pantalla vuelve a «ANTENA OMEGA».')
 + h2('Cómo sabe la micro:bit qué bornas están unidas')
 + figsvg(svg.escaneo(), '')
 + ol(['Cada borna va con <b>un solo cable</b> a la patita <b>S</b> de un pin de la micro:bit. Nunca a V ni a G.',
       'Todos los pines «escuchan» con su resistencia interna activada, así que leen 1.',
       'La micro:bit pone a 0 un pin cada vez y mira qué otros pines bajan a 0: esos están unidos por un cable.',
       'Repite con los 8 pines y obtiene un mapa de conexiones. Lo comprueba 3 veces seguidas antes de dar el resultado, para evitar falsos contactos.'])
 + caja('ojo', P('Ningún pin se pone nunca a 1, así que <b>no hay cortocircuito posible</b>, conecten lo que conecten. Es una prueba de continuidad, como la de un polímetro.'))
 + h2('Montaje')
 + tabla(['Fila de arriba', 'Pin', 'Fila de abajo', 'Pin'], [[ARRIBA[i][0], ARRIBA[i][1], ABAJO[i][0], ABAJO[i][1]] for i in range(4)])
 + ul(['Caja estanca de 140 × 105 mm con dos tapas impresas: arriba la consola de 8 bornas (agujeros de 7,5 mm) y abajo el marco de la LCD con «esero». Las tapas sirven de plantilla para taladrar.',
       'Dentro: micro:bit V2 en shield Keyestudio, LCD en el conector IIC (puente V2 en 5V), alimentación por batería USB o por el jack del shield.',
       'Cada borna: terminal de soldar bajo la tuerca → cable → Dupont hembra a la patita <b>S</b> de su pin.',
       'Pines libres elegidos: 1, 2, 8, 9, 13, 14, 15 y 16. No se usan 0 (altavoz), 3, 4, 6, 7 y 10 (matriz de LED), 5 y 11 (botones), 12 (reservado) ni 19 y 20 (I2C de la pantalla).'])
 + P('La solución está en <a href="soluciones.html">Soluciones para monitores</a>.')
)

# =================================================================== 06 · CONSOLA
pagina('consola.html',
 '<p class="intro">La consola de Control de Misión es una página web que funciona sin Internet. Simula la telemetría de la EEI con datos reales de su órbita: '
 'el globo, la traza sobre la Tierra, la altitud y la velocidad.</p>'
 + '<p><a class="btn" href="%s" target="_blank" rel="noopener">%s Abrir la consola</a> <a class="btn btn2" style="color:var(--deep);border-color:var(--line)" href="%s03_Simulador/codigo-orbita-simulador.html" download>%s Descargar para usar sin Internet</a></p>' % (
     SIM, icon('externo', 16), DL, icon('descarga', 16))
 + fig('img/capturas/sim-inicio.jpg', 'Consola al empezar: EEI fuera de órbita', 'Al empezar: alarma «fuera de órbita» e identificación del equipo.', 'lamina captura')
 + h2('Cómo se usa')
 + ol(['Chrome o Edge a pantalla completa, en 1 o 2 ordenadores del Open Lab.',
       'El equipo escribe su <b>nombre</b> y elige su <b>número de equipo (1–6)</b>, que está en su cuaderno.',
       'Escribe las 7 líneas <code>eei.ORDEN(número);</code> en el orden del manual de vuelo y pulsa <b>Compilar y transmitir</b>.',
       'Si algo falla, cada línea dice qué pasa: orden que no existe, orden en el paso equivocado o número que no cuadra. Desde el 2.º intento aparece «Pedir ayuda a Control». Acepta minúsculas y tildes.',
       'Con el programa correcto la EEI vuelve a su órbita, el equipo envía un mensaje a la tripulación y aparece su certificado.'])
 + fig('img/capturas/sim-error.jpg', 'Consola con diagnóstico de errores', 'Diagnóstico línea a línea: aquí dos órdenes están cambiadas de paso y un número no cuadra.', 'lamina captura')
 + fig('img/capturas/sim-exito.jpg', 'EEI en órbita nominal', '¡Órbita recuperada! Enlace restablecido y mensaje a la tripulación.', 'lamina captura')
 + h2('Panel del monitor')
 + P('Se abre con <code>Ctrl + Mayús + M</code> o con un triple clic en «ESA». Desde ahí: nueva misión, sonido, demo, ver la solución, '
     'conectar la base por USB (MB-16, opcional) y <b>«Probar con las 6 brújulas»</b> para comprobar la radio.')
 + caja('idea', P('La base (MB-16) es opcional: es una micro:bit conectada por USB al ordenador de la consola. Con ella, al validar el programa, '
                  'la brújula del equipo celebra y muestra su mensaje. La conexión usa Web Serial, por eso hace falta Chrome o Edge.'))
)

# =================================================================== 07 · PROGRAMAS
hex_rows = []
for k in CIRCUITO:
    b = BALIZAS[k]
    n = b['nombre'].lower().replace('é', 'e')
    hex_rows.append([b['mb'], 'Baliza %s' % b['nombre'], '<a href="%s04_Programas_microbit/baliza-%s.hex" download>baliza-%s.hex</a>' % (DL, n, n)])
hex_rows.append(['MB-07 y MB-08', 'Estaciones OMEGA 1 y 2', '<a href="%s04_Programas_microbit/omega.hex" download>omega.hex</a>' % DL])
for q in range(1, 7):
    hex_rows.append([mb_brujula(q), 'Brújula del equipo %d' % q, '<a href="%s04_Programas_microbit/brujula-equipo%d.hex" download>brujula-equipo%d.hex</a>' % (DL, q, q)])
hex_rows.append(['MB-15', 'Brújula de repuesto', 'la del equipo cuya brújula falle'])
hex_rows.append(['MB-16', 'Base USB de la consola (opcional)', '<a href="%s04_Programas_microbit/base.hex" download>base.hex</a>' % DL])
fuentes = ''
for f, t in (('baliza.ts', 'Baliza (datos de ALFA)'), ('brujula.ts', 'Brújula (equipo 1)'), ('omega.ts', 'Estación OMEGA'), ('base.ts', 'Base USB')):
    src = open(os.path.join(AQUI, 'estaticos', 'descargas', '04_Programas_microbit', 'codigo_fuente', f), encoding='utf-8').read()
    fuentes += '<details class="ver"><summary>%s · <code>%s</code></summary><pre class="code"><code>%s</code></pre></details>' % (t, f, e(src))
pagina('programas.html',
 '<p class="intro">El taller usa <b>16 micro:bit V2</b>. Todos los programas están hechos con MakeCode (JavaScript) y se cargan arrastrando un archivo <code>.hex</code>.</p>'
 + h2('Las 16 micro:bit')
 + tabla(['N.º', 'Función', 'Programa'], hex_rows)
 + caja('idea', P('Etiquetad cada placa con su número (MB-01 … MB-16) con cinta de carrocero. Así, si algo falla, se sabe al momento qué programa lleva.'))
 + h2('Cargar un programa')
 + ol(['Conecta la micro:bit al ordenador por USB, <b>con el shield sin alimentación</b>.', 'Aparece una unidad llamada <b>MICROBIT</b>.',
       'Arrastra el <code>.hex</code> que le toca. La luz de la placa parpadea mientras se copia y la micro:bit se reinicia sola.'])
 + h2('Cambiar los datos de una placa')
 + P('Abre el código fuente en <a href="https://makecode.microbit.org/" target="_blank" rel="noopener">MakeCode</a> (pestaña JavaScript, pega el código). '
     'Las balizas necesitan además la extensión de la pantalla I2C LCD1602.')
 + ul(['<b>Baliza</b>: cambia solo las 4 primeras líneas (<code>NOMBRE</code>, <code>LETRA</code>, <code>PALABRA</code>, <code>NUMERO</code>).',
       '<b>Brújula</b>: cambia <code>EQUIPO</code> (1 a 6). Los umbrales <code>UMBRAL_CERCA</code> (−60) y <code>UMBRAL_GUARDAR</code> (−65) se ajustan al calibrar.'])
 + fuentes
 + h2('La radio')
 + figsvg(svg.radio(), '', oscura=False)
 + tabla(['Grupo', 'Banda', 'Potencia', 'Brújula: «aquí»', 'Brújula: guardar'],
         [[str(RADIO['grupo']), str(RADIO['banda']), RADIO['potencia'], 'señal &gt; %d' % RADIO['cerca'], 'señal &gt; %d' % RADIO['guardar']]])
 + ul(['<code>B:&lt;letra&gt;</code> latido de cada baliza, cada segundo.', '<code>C:&lt;letra&gt;:&lt;orden&gt;:&lt;número&gt;</code> fragmento, al pulsar el botón.',
       '<code>OK:&lt;equipo&gt;</code> y <code>M:&lt;equipo&gt;:&lt;texto&gt;</code> de la base al terminar: solo los muestra la brújula de ese equipo.'])
 + caja('monitor', P('<b>Calibración en el museo, con gente:</b> a 1 m de cada baliza, tocad el logo de la brújula. Si sale menos de −60, recompilad las brújulas con umbrales más bajos.'))
)

# =================================================================== 08 · IMPRESIÓN 3D
pagina('impresion-3d.html',
 '<p class="intro">Todas las piezas son diseños propios en OpenSCAD, con su <code>.scad</code> editable y los <code>.stl</code> listos para imprimir.</p>'
 + h2('Bandeja de cada baliza')
 + fig('img/piezas/bandeja.jpg', 'Piezas de la bandeja de una baliza', 'Marco de la LCD, marco de la ranura del shield, anillo del pulsador y placa identificativa.')
 + ul(['Marco de la LCD: 92 × 52 mm, hueco de 72,4 × 25,4 mm, agujeros a 75 × 31 mm, tornillos M3 de cabeza redonda.',
       'Marco de la ranura del shield: corte en la tapa de la caja de 61,3 × 13,8 mm.', 'Una bandeja por baliza: la placa lleva su nombre.'])
 + '<div class="descargas">' + ''.join(dl('%s05_Impresion3D/balizas/bandeja_baliza_%s.stl' % (DL, n), 'Bandeja %s' % n.upper(), 'STL') for n in ('alfa', 'beta', 'gamma', 'delta', 'epsilon', 'zeta'))
 + dl(DL + '05_Impresion3D/balizas/marcos_baliza.scad', 'Diseño editable', 'OpenSCAD') + '</div>'
 + h2('Brújula: mini satélite')
 + '<div class="galeria">' + fig('img/piezas/sat_prueba.jpg', 'Pieza de prueba', 'Pieza de prueba: solo el frontal, para comprobar el ajuste.')
 + fig('img/piezas/sat_tapa_int.jpg', 'Interior de la tapa', 'Interior de la tapa: cuna del portapilas y postes.')
 + fig('img/fotos/brujula-prototipo.jpg', 'Prototipo impreso', 'Uno de los prototipos durante el diseño.') + '</div>'
 + ol(['Imprime <code>satelite_prueba.stl</code> y prueba tu micro:bit. Si entra muy dura o queda floja, ajusta el parámetro <code>RIB_I</code> del <code>.scad</code>.',
       'Imprime <code>satelite_cuerpo.stl</code> con el frontal sobre la cama.',
       'Imprime <code>satelite_tapa.stl</code>. El texto y el logo van grabados 0,4 mm.',
       'Cierra con 4 tornillos M3 × 10.'])
 + caja('idea', P('Para que el grabado de la tapa salga limpio, en el laminador activad «puentes» y reducid un poco la velocidad de la primera capa. '
                  'El <code>.scad</code> necesita <code>logo_crg.scad</code> en la misma carpeta.'))
 + '<div class="descargas">' + dl(DL + '05_Impresion3D/brujula_satelite/satelite_cuerpo.stl', 'Cuerpo', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_tapa.stl', 'Tapa', 'STL')
 + dl(DL + '05_Impresion3D/brujula_satelite/satelite_prueba.stl', 'Pieza de prueba', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_brujula.scad', 'Diseño editable', 'OpenSCAD')
 + dl(DL + '05_Impresion3D/brujula_satelite/logo_crg.scad', 'Logo del club', 'OpenSCAD') + '</div>'
 + h2('Tapas de la estación OMEGA')
 + '<div class="galeria">' + fig('img/piezas/omega_bornas.jpg', 'Tapa de 8 bornas', 'Consola de 8 bornas (104 × 44 × 3 mm, agujeros de 7,7 mm).')
 + fig('img/piezas/omega_lcd.jpg', 'Marco de la LCD', 'Marco de la LCD con «esero» (84 × 42 × 3 mm).') + '</div>'
 + '<div class="descargas">' + dl(DL + '05_Impresion3D/omega/omega_tapa_bornas.stl', 'Tapa de bornas', 'STL') + dl(DL + '05_Impresion3D/omega/omega_tapa_lcd.stl', 'Marco de la LCD', 'STL')
 + dl(DL + '05_Impresion3D/omega/tapas_omega.scad', 'Diseño editable', 'OpenSCAD') + dl(DL + '05_Impresion3D/insignia/insignia.scad', 'Insignia de la misión', 'OpenSCAD') + '</div>'
)

# =================================================================== 09 · SESIÓN
pagina('sesion.html',
 '<p class="intro">Todo lo necesario para organizar una sesión: qué recibe cada equipo, quién hace qué y qué comprobar antes de empezar.</p>'
 + h2('Qué entregar a cada equipo')
 + tabla(['Material', 'Notas'], [
     ['<b>Cuaderno de misión</b>', '4 páginas A4 a doble cara, grapadas (2 hojas). Cada equipo tiene el suyo, con su ruta. Pág. 1: informe de situación, brújula y puestos. Págs. 2–3: las 6 balizas con casillas y sellos. Pág. 4: OMEGA, manual de vuelo y las 7 líneas del programa'],
     ['<b>Mapa del Parque</b>', 'El oficial del museo, con los 6 lugares marcados (sin numerar: el orden lo da el cuaderno)'],
     ['<b>Bolígrafo</b>', 'Uno por equipo'],
     ['<b>Brújula</b>', 'La de su número: equipo 1 = MB-09 … equipo 6 = MB-14. Entregadla encendida: muestra EQ1, EQ2…']])
 + '<div class="docprev">' + ''.join('<a href="%s01_Documentos/codigo-orbita-cuadernos-de-mision.pdf" target="_blank" rel="noopener"><img src="img/docs/cuadernos-de-mision-p%d.jpg" alt="Cuaderno de misión, página %d" loading="lazy"></a>' % (DL, i, i) for i in range(1, 5)) + '</div>'
 + h2('Puestos a bordo')
 + P('Se turnan en cada baliza, para que todos pasen por todos:')
 + '<div class="tres"><div>%s<h3>Radar</h3><p>Lleva la brújula y guía al equipo.</p></div><div>%s<h3>Comandante</h3><p>Anota los fragmentos en el cuaderno.</p></div>'
   '<div>%s<h3>Ingeniería</h3><p>Conecta los cables de OMEGA.</p></div><div>%s<h3>Comunicaciones</h3><p>Escribe el programa en la consola.</p></div></div>' % (
       icon('brujula', 26), icon('historia', 26), icon('antena', 26), icon('consola', 26))
 + P('<b>Adulto acompañante:</b> mantiene al grupo junto y a buen ritmo y cuida las normas del museo. Bajo cada pista tiene, en letra pequeña, el lugar exacto por si se atascan. La brújula y el cuaderno los llevan los niños.')
 + h2('Monitores')
 + tabla(['Monitor', 'Dónde', 'Tarea'], [['M1', 'Open Lab', 'Briefing, consola y cierre'], ['M2 y M3', 'Ruta', 'Repartidos entre las balizas'], ['M4 (recomendable)', 'Open Lab', 'Estaciones OMEGA']])
 + P('Mínimo 3 monitores. Cada uno lleva impresa la <a href="soluciones.html">chuleta</a>.')
 + h2('Lista de comprobación')
 + h3('El día anterior')
 + ul(['Programas cargados y micro:bit etiquetadas (MB-01 a MB-16).', 'Baterías cargadas y pilas de repuesto.', 'Calibración de radio en el museo.',
       'Puntos acordados con el personal.', 'Cuadernos impresos a doble cara y grapados; mapas marcados.', 'Chuleta impresa para cada monitor.', 'Consola probada.'])
 + h3('30 minutos antes')
 + ul(['Balizas colocadas: pulsad cada una y comprobad la pantalla.', '6 brújulas encendidas (EQ1…EQ6).', 'OMEGA sin cables.', 'Consola en «Nueva misión».', 'Kits, sellos e insignias.'])
 + h2('Plan B')
 + tabla(['Problema', 'Solución'], [
     ['Falla una brújula', 'MB-15 con el programa de ese equipo; los fragmentos siguen en el cuaderno'],
     ['Falla una baliza', 'El monitor dicta la orden y el número (chuleta)'],
     ['OMEGA no responde', 'El monitor da ANTENA 5 tras comprobar que el equipo ha resuelto las pistas'],
     ['Falla la consola', 'Validar el cuaderno con la solución de la chuleta y dar el certificado'],
     ['Llueve', 'ZETA es la única baliza exterior: el monitor da el fragmento en la puerta']])
)

# =================================================================== 10 · SOLUCIONES
sol = solucion()
sol_rows = [[str(p), n, BALIZAS[[k for k in BALIZAS if BALIZAS[k]['nombre'] == n][0]]['lugar_corto'] if n != 'OMEGA' else 'Open Lab', '<code>eei.%s(%s);</code>' % (o, num)] for p, n, o, num in sol]
codigo_final = '\n'.join('eei.%s(%s);' % (o, num) for p, n, o, num in sol)
pagina('soluciones.html',
 '<div class="sello">%s<div><b>Solo para monitores.</b> Esta página tiene las soluciones del taller. No la enseñéis a los equipos. '
 'Para verla, pulsad sobre cada bloque difuminado.</div></div>' % icon('candado', 34)
 + h2('El programa correcto')
 + P('Orden del manual de vuelo, con la baliza de la que sale cada fragmento:')
 + '<div class="oculto">' + tabla(['Paso', 'Baliza', 'Lugar', 'Comando'], sol_rows) + code(codigo_final) + '</div>'
 + h3('Por qué este orden (manual de vuelo del cuaderno)')
 + '<div class="oculto"><ol class="pasos">' + ''.join('<li>%s <b>→ %s</b></li>' % (e(MANUAL[i]), sol[i][2]) for i in range(7)) + '</ol></div>'
 + h2('Fragmento de cada baliza')
 + '<div class="oculto">' + tabla(['Baliza', 'N.º', 'Lugar', 'Pantalla'], [[BALIZAS[k]['nombre'], BALIZAS[k]['mb'], BALIZAS[k]['lugar_corto'],
                                    lcd('ORDEN: ' + BALIZAS[k]['orden'], 'NUMERO: ' + BALIZAS[k]['numero'])] for k in CIRCUITO]
                                  + [['OMEGA', 'MB-07/08', 'Open Lab', lcd('ORDEN: ANTENA', 'NUMERO: 5')]]) + '</div>'
 + h2('Solución de OMEGA')
 + '<div class="oculto">' + figsvg(svg.bornas(True), 'Los 4 cables correctos.')
 + tabla(['Arriba', 'Pin', '→ Abajo', 'Pin', 'Por qué'], [
     ['rojo', 'P2', 'amarillo', 'P13', 'Pista 2: el Sol es amarillo'],
     ['azul', 'P9', 'rojo', 'P16', 'Pista 3: Marte es rojo'],
     ['verde', 'P1', 'azul', 'P14', 'Pista 1: quedan azul y verde abajo; verde no puede ir con verde'],
     ['amarillo', 'P8', 'verde', 'P15', 'La que queda']]) + '</div>'
 + h2('Rutas')
 + tabla(['Equipo', 'Brújula', 'Recorrido'], filas_rutas)
 + caja('monitor', P('Todo esto está también en la <a href="%s01_Documentos/codigo-orbita-chuleta-del-monitor.pdf" target="_blank" rel="noopener">chuleta del monitor (PDF, 2 páginas)</a>, '
                     'para llevarla impresa.' % DL))
)

# =================================================================== 11 · DESCARGAS
pagina('descargas.html',
 '<p class="intro">Todo el material del taller. El paquete completo trae la misma estructura de carpetas que se describe aquí.</p>'
 + '<p><a class="btn" href="%sCodigo-Orbita.zip" download>%s Descargar todo (.zip)</a></p>' % (DL, icon('descarga', 16))
 + h2('Documentos para imprimir')
 + '<div class="docprev">' + ''.join('<a href="%s01_Documentos/%s" target="_blank" rel="noopener"><img src="img/docs/%s" alt="%s" loading="lazy"></a>' % (DL, f, i, a) for f, i, a in [
     ('codigo-orbita-cuadernos-de-mision.pdf', 'cuadernos-de-mision-p1.jpg', 'Cuaderno de misión'),
     ('codigo-orbita-chuleta-del-monitor.pdf', 'chuleta-del-monitor-p1.jpg', 'Chuleta del monitor'),
     ('codigo-orbita-guia-responsables.pdf', 'guia-responsables-p1.jpg', 'Guía para responsables')]) + '</div>'
 + '<div class="descargas">'
 + dl(DL + '01_Documentos/codigo-orbita-cuadernos-de-mision.pdf', 'Cuadernos de misión', '4 páginas por equipo (1 a 6), A4 doble cara')
 + dl(DL + '01_Documentos/codigo-orbita-chuleta-del-monitor.pdf', 'Chuleta del monitor', 'Soluciones, rutas y averías')
 + dl(DL + '01_Documentos/codigo-orbita-guia-responsables.pdf', 'Guía para responsables', 'El taller completo')
 + dl(DL + '01_Documentos/codigo-orbita-guia-responsables.md', 'Guía (editable)', 'Markdown') + '</div>'
 + h2('Infografías')
 + '<div class="galeria">' + fig('img/docs/codigo-orbita-infografia.jpg', 'Infografía del taller', 'Infografía de presentación.') + fig('img/docs/codigo-orbita-ficha-tecnica.jpg', 'Ficha técnica', 'Ficha técnica: conexiones, pines, radio, numeración y rutas.') + '</div>'
 + h2('Consola')
 + '<div class="descargas">' + dl(DL + '03_Simulador/codigo-orbita-simulador.html', 'Consola de Control de Misión', 'Funciona sin Internet · Chrome o Edge') + '</div>'
 + h2('Programas micro:bit')
 + '<div class="descargas">' + ''.join(dl('%s04_Programas_microbit/baliza-%s.hex' % (DL, n), 'Baliza %s' % n.upper(), BALIZAS[k]['mb']) for k, n in zip(CIRCUITO, ('alfa', 'beta', 'gamma', 'delta', 'epsilon', 'zeta')))
 + dl(DL + '04_Programas_microbit/omega.hex', 'Estación OMEGA', 'MB-07 y MB-08')
 + ''.join(dl('%s04_Programas_microbit/brujula-equipo%d.hex' % (DL, q), 'Brújula equipo %d' % q, mb_brujula(q)) for q in range(1, 7))
 + dl(DL + '04_Programas_microbit/base.hex', 'Base USB', 'MB-16 (opcional)')
 + ''.join(dl('%s04_Programas_microbit/codigo_fuente/%s' % (DL, f), 'Código fuente: ' + f, 'MakeCode JavaScript') for f in ('baliza.ts', 'brujula.ts', 'omega.ts', 'base.ts')) + '</div>'
 + h2('Impresión 3D')
 + P('Los archivos STL y OpenSCAD están en <a href="impresion-3d.html">Impresión 3D</a>, junto a cada pieza.')
)

# ------------------------------------------------------------------ portada
def portada():
    cards = ''.join('<a class="card%s" href="%s"><span class="card-ico">%s</span><span class="card-tag">%s</span><span class="card-t">%s</span><span class="card-d">%s</span></a>' % (
        ' secreto' if f == 'soluciones.html' else '', f, icon(ic, 24), n, e(t), e(d)) for f, n, t, ic, d in SECCIONES)
    return ('<section class="hero"><div><p class="kicker">%s · ESERO Spain · ESA</p><h1>Código <em>Órbita</em></h1>'
            '<p class="tagline">&gt; eei.estado = "FUERA DE ÓRBITA"</p>'
            '<p class="lead">Un taller del <b>Club Robótica Granada</b> en el Parque de las Ciencias de Granada: equipos de familias buscan radiobalizas con una brújula '
            'de radio hecha con micro:bit, reparan una antena y programan el rescate de la Estación Espacial Internacional.</p>'
            '<a class="btn" href="mision.html">%s Empezar la misión</a><a class="btn btn2" href="%s" target="_blank" rel="noopener">%s Abrir la consola</a>'
            '<div class="stats"><span><b>%s</b>minutos</span><span><b>6</b>radiobalizas</span><span><b>≤ %d</b>equipos</span><span><b>16</b>micro:bit</span></div></div>'
            '<div class="hero-art">%s</div></section>'
            '<section class="panel home-sec"><h2>Contenidos</h2><p>Todo lo necesario para volver a hacer el taller: la historia, cómo funciona cada pieza, los programas, las piezas 3D y los documentos.</p>'
            '<div class="cards">%s</div></section>'
            '<section class="panel home-sec"><h2>Cómo usar esta web</h2><div class="tres">'
            '<div>%s<h3>Para entender el taller</h3><p>Empieza por «La misión» y «Cómo funciona»: en diez minutos tienes la visión completa.</p></div>'
            '<div>%s<h3>Para montarlo</h3><p>Balizas, brújula, OMEGA, programas e impresión 3D explican cada pieza con sus conexiones y archivos.</p></div>'
            '<div>%s<h3>Para el día del taller</h3><p>«Organizar la sesión» y la chuleta de soluciones son lo que el equipo de monitores lleva encima.</p></div></div></section>'
            ) % (CLUB, icon('cohete', 16), SIM, icon('externo', 16), DURACION.replace(' min', ''), MAX_EQUIPOS, svg.ventana(), cards,
                 icon('historia', 26), icon('cubo', 26), icon('equipo', 26))

# ------------------------------------------------------------------ plantilla
def plantilla(titulo, cuerpo, actual=None, desc=''):
    nav = ''.join('<a href="%s"%s>%s</a>' % (f, ' class="on"' if f == actual else '', e(t if len(t) < 16 else t.split()[0])) for f, n, t, ic, d in SECCIONES)
    if actual:
        side = '<p class="side-t">Misión</p><a href="index.html"><span class="n">⌂</span>Inicio</a>'
        for f, n, t, ic, d in SECCIONES:
            if f == 'soluciones.html': side += '<div class="sep"></div>'
            side += '<a href="%s" class="%s%s"><span class="n">%s</span>%s</a>' % (f, 'on' if f == actual else '', ' secreto' if f == 'soluciones.html' else '', n, e(t))
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', cuerpo)
        if heads:
            side += '<div class="toc"><p class="side-t">En esta página</p>' + ''.join('<a href="#%s">%s</a>' % (i, re.sub('<[^>]+>', '', h)) for i, h in heads) + '</div>'
        i = [s[0] for s in SECCIONES].index(actual)
        sec = SECCIONES[i]
        pag = '<nav class="pagin">'
        if i > 0: pag += '<a href="%s"><small>← ANTERIOR</small>%s</a>' % (SECCIONES[i - 1][0], e(SECCIONES[i - 1][2]))
        if i < len(SECCIONES) - 1: pag += '<a class="sig" href="%s"><small>SIGUIENTE →</small>%s</a>' % (SECCIONES[i + 1][0], e(SECCIONES[i + 1][2]))
        pag += '</nav>'
        main = ('<div class="layout with-side"><aside class="side panel">%s</aside><main class="panel"><p class="crumbs"><a href="index.html">Código Órbita</a> / %s</p>'
                '<h1>%s</h1>%s%s</main></div>') % (side, sec[1], e(sec[2]), cuerpo, pag)
    else:
        main = '<div class="layout">%s</div>' % cuerpo
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><meta name="author" content="%s">'
            '<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns=%%22http://www.w3.org/2000/svg%%22 viewBox=%%220 0 100 100%%22%%3E%%3Ccircle cx=%%2250%%22 cy=%%2250%%22 r=%%2240%%22 fill=%%22%%231f63c6%%22/%%3E%%3Cellipse cx=%%2250%%22 cy=%%2250%%22 rx=%%2248%%22 ry=%%2214%%22 fill=%%22none%%22 stroke=%%22%%23bfe3ff%%22 stroke-width=%%226%%22 transform=%%22rotate(-25 50 50)%%22/%%3E%%3C/svg%%3E">'
            '<link rel="stylesheet" href="estilo.css"></head><body><div class="cielo"></div>%s'
            '<header class="top"><a class="brand" href="index.html">%s CÓDIGO <em>ÓRBITA</em></a><button class="menu-btn" type="button" aria-label="Menú">☰</button>'
            '<nav class="topnav">%s</nav></header>%s'
            '<footer><div class="fin"><span>Taller creado por el <b><a href="%s">%s</a></b> para ESERO Spain (ESA) y el Parque de las Ciencias de Granada (Open Lab).</span>'
            '<span>© Pablo Moraga · %s · Material educativo con licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license">CC BY-NC 4.0</a> · '
            '<a href="%s">Código en GitHub</a></span></div>'
            '<p class="hint" style="color:#9fb6dc;padding:8px 4px">micro:bit es una marca de la Micro:bit Educational Foundation. ESA, ESERO e IKEA son marcas de sus propietarios; '
            'se citan solo para describir el material. Todas las ilustraciones y el fondo son originales.</p></footer>'
            '<script src="app.js"></script></body></html>') % (
        e(titulo), e(desc), CLUB, svg.eei('eei-lado', 'l'), icon('globo', 22), nav, main, CLUB_URL, CLUB, CLUB, REPO)

# ------------------------------------------------------------------ construir
def construir():
    if os.path.exists(SALIDA): shutil.rmtree(SALIDA)
    os.makedirs(SALIDA)
    est = os.path.join(AQUI, 'estaticos')
    shutil.copytree(os.path.join(est, 'img'), os.path.join(SALIDA, 'img'))
    shutil.copytree(os.path.join(est, 'descargas'), os.path.join(SALIDA, 'descargas'))
    os.makedirs(os.path.join(SALIDA, 'simulador'))
    shutil.copy(os.path.join(est, 'descargas', '03_Simulador', 'codigo-orbita-simulador.html'), os.path.join(SALIDA, 'simulador', 'index.html'))
    for f in ('estilo.css', 'app.js'): shutil.copy(os.path.join(AQUI, f), SALIDA)
    open(os.path.join(SALIDA, '.nojekyll'), 'w').close()
    def w(name, s): open(os.path.join(SALIDA, name), 'w', encoding='utf-8').write(s)
    w('index.html', plantilla('Código Órbita · Club Robótica Granada', portada(), None,
                              'Taller del Club Robótica Granada: radiobalizas, brújulas micro:bit y programación para rescatar la EEI.'))
    for f, n, t, ic, d in SECCIONES:
        w(f, plantilla('%s · Código Órbita' % t, CONTENIDO[f], f, d))
    print('Web generada en', os.path.normpath(SALIDA), '·', len(SECCIONES) + 1, 'páginas')

if __name__ == '__main__':
    construir()

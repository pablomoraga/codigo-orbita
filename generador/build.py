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
 ('material.html', '10', 'Material y compra', 'material', 'Lista completa de lo que hay que comprar, imprimir y preparar, con cantidades.'),
 ('descargas.html', '11', 'Descargas', 'descarga', 'Cuadernos de misión, infografías, vídeos, consola, programas y piezas 3D.'),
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
 + h2('Vídeo de inicio: la transmisión')
 + P('Para arrancar el taller, el monitor anuncia que la actividad prevista no se va a poder hacer: la tripulación de la Estación Espacial acaba de enviar un mensaje urgente. Entonces se proyecta este vídeo (1 min).')
 + '<figure class="lamina oscura"><video controls preload="none" playsinline poster="img/videos/poster-transmision.jpg" style="width:100%%;border-radius:10px;display:block"><source src="%s06_Videos/codigo-orbita-transmision.mp4?v=2" type="video/mp4"></video><figcaption>Transmisión de emergencia desde la EEI. <a href="%s06_Videos/codigo-orbita-transmision.mp4" download>Descargar el vídeo</a></figcaption></figure>' % (DL, DL)
 + caja('idea', P('Frase para presentarlo: <i>«Teníamos preparado otro taller, pero no va a poder ser: la tripulación de la Estación Espacial Internacional nos ha enviado un mensaje urgente. Escuchad…»</i> '
                  'El mensaje lo firma la tripulación, sin nombre: mejor no atribuirlo a un astronauta real.'))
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
 + h2('Vídeo de cierre: misión cumplida')
 + P('Cuando el último equipo ha devuelto la EEI a su órbita en la consola, se proyecta el vídeo de cierre (49 s): la estación confirma el programa, recupera altitud y la tripulación da las gracias al equipo de rescate.')
 + '<figure class="lamina oscura"><video controls preload="none" playsinline poster="img/videos/poster-mision-cumplida.jpg" style="width:100%%;border-radius:10px;display:block"><source src="%s06_Videos/codigo-orbita-mision-cumplida.mp4?v=2" type="video/mp4"></video><figcaption>Enlace restablecido: misión cumplida. <a href="%s06_Videos/codigo-orbita-mision-cumplida.mp4" download>Descargar el vídeo</a></figcaption></figure>' % (DL, DL)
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
     ['0–4', 'Open Lab', 'Vídeo de la transmisión (1 min), puestos y entrega de kits'],
     ['4–26', 'Parque', '6 balizas, unos 3–4 min cada una contando el camino'],
     ['26–31', 'Open Lab', 'Estación OMEGA (2 estaciones)'],
     ['31–38', 'Open Lab', 'Consola: programa, la EEI vuelve a su órbita, mensaje y certificado'],
     ['38–40', 'Open Lab', 'Vídeo «Misión cumplida», sellos, insignia y devolución de la brújula']])
 + caja('monitor', P('El tiempo es ajustado. <b>Salidas escalonadas de 1–2 min</b> evitan colas en OMEGA y en la consola. '
                     'A los 25 min, el monitor de ruta envía al Open Lab a los equipos retrasados y les dicta los fragmentos que falten.'))
)

# =================================================================== 03 · BALIZAS
tarjetas_balizas = ''
for k in CIRCUITO:
    b = BALIZAS[k]
    tarjetas_balizas += ('<article class="baliza"><div class="baliza-h"><span class="gr">%s</span><div><b>%s</b><span>%s · %s</span></div></div>'
                         '<div class="baliza-b"><p><span class="et">Dónde está</span>%s</p><p><span class="et">Transmisión y pista (cuaderno)</span><i>%s</i></p>'
                         '<p><span class="et">Dato espacial</span>%s</p></div></article>') % (
        b['griego'], b['nombre'], b['mb'], b['lugar_corto'], e(b['lugar']), e(b['transmision']), e(b['dato']))
pagina('balizas.html',
 '<p class="intro">Seis radiobalizas repartidas por el Parque de las Ciencias. Cada una guarda un fragmento del programa y emite un «latido» de radio cada segundo para que las brújulas la encuentren.</p>'
 + '<div class="galeria">' + figsvg(svg.ilus_baliza(), 'Una baliza: caja con pantalla, placa con su nombre y pulsador arcade.')
 + fig('img/piezas/bandeja.jpg', 'Piezas impresas de la bandeja de una baliza', 'Bandeja impresa de cada baliza: marco de la LCD, marco de la ranura, anillo del pulsador y placa.') + '</div>'
 + h2('Dónde están en el Parque')
 + '<div class="balizas">' + tarjetas_balizas + '</div>'
 + caja('ojo', ul(['<b>Sala Explora</b> es para niños de 3 a 10 años, con sesiones guiadas: la baliza va <b>en la entrada</b>, fuera de la sala.',
                   '<b>EXPLORA el Desván del Museo</b> tiene franjas horarias: mejor también en la entrada.',
                   '<b>Tocar el cielo</b> es una exposición temporal: comprobad que sigue abierta y en qué planta va la baliza.',
                   '<b>Torre de Observación</b>: fuera, cerca de la torre; no hace falta subir. Es la única exterior: si llueve, el monitor da el fragmento en la puerta.']),
        'Cuidado con')
 + h3('Cómo colocarlas')
 + ul(['Acordad los puntos exactos con el personal del museo y apuntadlos en la chuleta del monitor.',
       'Entre 0,8 y 1,3 m de altura, sin bloquear el paso ni tocar módulos o vitrinas.',
       'Separadas al menos 12–15 m, o con una pared en medio, para que las brújulas no se confundan.'])
 + h2('Qué hace una baliza')
 + ol(['En reposo la pantalla está apagada y la baliza emite su latido de radio <code>B:&lt;letra&gt;</code> cada segundo.',
       'Al pulsar el botón grande aparece ' + lcd('BALIZA ALFA', 'Fragmento:') + ' con un pitido y la letra en la matriz de la micro:bit.',
       'A los 2,5 s muestra el fragmento durante 20 s, en dos líneas fijas: ' + lcd('ORDEN: ???????', 'NUMERO: ??'),
       'También lo envía por radio (<code>C:A:&lt;orden&gt;:&lt;número&gt;</code>): solo lo guardan las brújulas que están pegadas a la baliza.'])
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
 + '<div class="galeria">' + figsvg(svg.ilus_brujula(), 'Frontal: botón A cuadrado, B redondo y la matriz de LED en modo radar.')
 + figsvg(svg.ilus_tapa(), 'Tapa trasera con el logo del Club Robótica Granada y «CÓDIGO ÓRBITA».') + '</div>'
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
 + '<div class="galeria">' + figsvg(svg.ilus_omega(), 'Un equipo a medias: 2 cables puestos y la pantalla pide los que faltan.')
 + fig('img/piezas/omega_montaje.jpg', 'Tapas de OMEGA sobre la caja', 'Las dos tapas impresas sobre la caja estanca de 140 × 105 mm.') + '</div>'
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
     ['¡Resuelto!', lcd('ORDEN: ???????', 'NUMERO: ??') + ' (el séptimo fragmento) y suena la melodía']])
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
 + P('La solución no se publica en la web: está en la chuleta del monitor, que el equipo organizador reparte aparte.')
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
 + fig('img/capturas/sim-error.jpg', 'Consola con diagnóstico de errores', 'Si algo falla, cada línea explica qué pasa (el código está difuminado para no desvelar la solución).', 'lamina captura')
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
for f, t in (('brujula.ts', 'Brújula (equipo 1)'), ('base.ts', 'Base USB')):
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
 + fig('img/piezas/sat_tapa_int.jpg', 'Interior de la tapa', 'Interior de la tapa: cuna del portapilas y postes.')+ '</div>'
 + ol(['Imprime <code>satelite_prueba.stl</code> y prueba tu micro:bit. Si entra muy dura o queda floja, ajusta el parámetro <code>RIB_I</code> del <code>.scad</code>.',
       'Imprime <code>satelite_cuerpo.stl</code> y <code>satelite_tapa.stl</code> tal como vienen orientados en el archivo.',
       'El texto y el logo de la tapa van grabados 0,4 mm.',
       'Cierra con 4 tornillos M3 × 10.'])
 + caja('idea', P('Para que el grabado de la tapa salga limpio, en el laminador activad «puentes» y reducid un poco la velocidad de la primera capa. '
                  'El <code>.scad</code> necesita <code>logo_crg.scad</code> en la misma carpeta.'))
 + '<div class="descargas">' + dl(DL + '05_Impresion3D/brujula_satelite/satelite_cuerpo.stl', 'Cuerpo', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_tapa.stl', 'Tapa', 'STL')
 + dl(DL + '05_Impresion3D/brujula_satelite/satelite_prueba.stl', 'Pieza de prueba', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_brujula.scad', 'Diseño editable', 'OpenSCAD')
 + dl(DL + '05_Impresion3D/brujula_satelite/logo_crg.scad', 'Logo del club', 'OpenSCAD') + '</div>'
 + h2('Tapas de la estación OMEGA')
 + '<div class="galeria">' + fig('img/piezas/omega_bornas.jpg', 'Tapa de 8 bornas', 'Consola de 8 bornas (104 × 44 × 3 mm): agujeros de 7,7 mm para bornas de 7,5 mm.')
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
 + P('Mínimo 3 monitores. Cada uno lleva impresa la chuleta del monitor (soluciones, rutas y averías). La chuleta y la guía completa no se publican en la web: pídelas al Club Robótica Granada.')
 + h2('Lista de comprobación')
 + h3('El día anterior')
 + ul(['Programas cargados y micro:bit etiquetadas (MB-01 a MB-16).', 'Baterías cargadas y pilas de repuesto.', 'Calibración de radio en el museo.',
       'Puntos acordados con el personal.', 'Cuadernos impresos a doble cara y grapados; mapas marcados.', 'Chuleta impresa para cada monitor.', 'Consola probada; en la pantalla Presentar pulsad «Sin conexión» para guardar la web y los vídeos.'])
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


# =================================================================== 10 · MATERIAL Y COMPRA
pagina('material.html',
 '<p class="intro">Todo lo necesario para montar el taller completo para 6 equipos. Las cantidades incluyen la brújula de repuesto.</p>'
 + caja('idea', P('Si vais a tener menos equipos, podéis hacer menos brújulas (una por equipo + 1 de repuesto). Las 6 balizas y las 2 estaciones OMEGA se necesitan siempre.'))
 + h2('Electrónica')
 + tabla(['Material', 'Cantidad', 'Para qué'], [
     ['micro:bit V2', '<b>16</b>', '6 balizas, 2 OMEGA, 6 brújulas, 1 de repuesto y 1 base USB (opcional)'],
     ['Shield Keyestudio Sensor Shield V2 para micro:bit', '<b>8</b>', '6 balizas + 2 OMEGA'],
     ['Pantalla LCD 1602 con módulo I2C (HW-61)', '<b>8</b>', '6 balizas + 2 OMEGA'],
     ['Pulsador arcade (24 o 30 mm)', '<b>6</b>', 'Uno por baliza. El anillo impreso se ajusta a la medida en el .scad'],
     ['Bornas para clavija banana (agujero de 7,5 mm en la tapa)', '<b>16</b>', '8 por OMEGA: 2 verdes, 2 rojas, 2 amarillas y 2 azules por estación'],
     ['Cables con clavija banana en los dos extremos', '<b>8</b>', '4 por estación OMEGA'],
     ['Cables Dupont hembra (y terminales para soldar a las bornas)', '<b>16</b>', 'Uno por borna, hasta la patita S de su pin'],
     ['Cables Dupont para la LCD (4 hilos)', '<b>8</b> juegos', 'Pantalla al conector IIC del shield'],
     ['Batería USB con modo de baja corriente', '<b>8</b>', '6 balizas + 2 OMEGA (OMEGA también puede ir por el jack del shield)'],
     ['Portapilas 2 × AAA para micro:bit', '<b>7</b>', '6 brújulas + 1 de repuesto'],
     ['Pilas AAA', '<b>14</b> + repuesto', '2 por brújula'],
     ['Cable USB para micro:bit', '1–2', 'Cargar programas y conectar la base'],
 ])
 + h2('Cajas y tornillería')
 + tabla(['Material', 'Cantidad', 'Para qué'], [
     ['Caja IKEA GLIS', '<b>6</b>', 'Una por baliza (se corta la tapa para la pantalla y el pulsador)'],
     ['Caja estanca de 140 × 105 mm', '<b>2</b>', 'Estaciones OMEGA'],
     ['Tornillos M3 × 10 mm (rosca chapa o autorroscantes)', '<b>28</b>', '4 por brújula × 7'],
     ['Tornillos M3 de cabeza redonda con tuerca', '<b>32</b>', '4 por pantalla LCD × 8'],
 ])
 + h2('Impresión 3D')
 + tabla(['Pieza', 'Cantidad', 'Archivo'], [
     ['Bandeja de baliza (marco LCD, marco de ranura, anillo y placa)', '<b>6</b>', 'una por baliza: bandeja_baliza_alfa … zeta.stl'],
     ['Brújula: cuerpo + tapa', '<b>7</b>', 'satelite_cuerpo.stl y satelite_tapa.stl'],
     ['Pieza de prueba del satélite', '1', 'satelite_prueba.stl (antes de imprimir los 7)'],
     ['Tapa de 8 bornas + marco de la LCD', '<b>2</b> juegos', 'omega_tapa_bornas.stl y omega_tapa_lcd.stl'],
     ['Insignias de la misión (opcional)', 'una por participante', 'insignia.scad'],
 ])
 + P('Detalles y descargas en <a href="impresion-3d.html">Impresión 3D</a>.')
 + h2('Papelería y sala')
 + tabla(['Material', 'Cantidad', 'Notas'], [
     ['Cuaderno de misión (4 páginas A4 a doble cara, grapadas)', '<b>1 por equipo</b>', 'Cada número de equipo tiene su propio cuaderno, con su ruta'],
     ['Mapa oficial del Parque con los 6 lugares marcados', '1 por equipo', 'Sin numerar: el orden lo da el cuaderno'],
     ['Bolígrafos', '1 por equipo', ''],
     ['Sellos para las balizas', '1 por monitor de ruta', 'Opcional'],
     ['Chuleta del monitor', '1 por monitor', 'No está en la web: pídela al Club Robótica Granada'],
     ['Cinta de carrocero y rotulador', '1', 'Etiquetar las micro:bit MB-01 … MB-16'],
     ['Ordenador con Chrome o Edge', '1–2', 'Consola de Control de Misión y pantalla Presentar'],
     ['Proyector o pantalla grande con altavoces', '1', 'Vídeos y pantalla Presentar'],
 ])
)

# =================================================================== 11 · DESCARGAS
pagina('descargas.html',
 '<p class="intro">Todo el material público del taller. La chuleta del monitor y la guía completa llevan las soluciones, así que no se publican aquí: pídelas al Club Robótica Granada.</p>'
 + '<p><a class="btn" href="%sCodigo-Orbita-publico.zip" download>%s Descargar todo (.zip)</a></p>' % (DL, icon('descarga', 16))
 + h2('Cuadernos de misión')
 + '<div class="docprev">' + ''.join('<a href="%s01_Documentos/codigo-orbita-cuadernos-de-mision.pdf" target="_blank" rel="noopener"><img src="img/docs/cuadernos-de-mision-p%d.jpg" alt="Cuaderno de misión, página %d" loading="lazy"></a>' % (DL, i, i) for i in range(1, 5)) + '</div>'
 + '<div class="descargas">' + dl(DL + '01_Documentos/codigo-orbita-cuadernos-de-mision.pdf', 'Cuadernos de misión', '4 páginas por equipo (1 a 6), A4 doble cara') + '</div>'
 + h2('Infografías')
 + '<div class="galeria">' + fig('img/docs/codigo-orbita-infografia.jpg', 'Infografía del taller', 'Infografía de presentación.') + fig('img/docs/codigo-orbita-ficha-tecnica.jpg', 'Ficha técnica', 'Ficha técnica: conexiones, pines, radio, numeración y rutas.') + '</div>'
 + h2('Vídeos')
 + '<div class="descargas">' + dl(DL + '06_Videos/codigo-orbita-transmision.mp4', 'Vídeo de inicio: la transmisión', '1 min · 1280×720') + dl(DL + '06_Videos/codigo-orbita-mision-cumplida.mp4', 'Vídeo de cierre: misión cumplida', '49 s · 1280×720') + '</div>'
 + h2('Consola')
 + '<div class="descargas">' + dl(DL + '03_Simulador/codigo-orbita-simulador.html', 'Consola de Control de Misión', 'Funciona sin Internet · Chrome o Edge') + '</div>'
 + h2('Programas micro:bit')
 + '<div class="descargas">' + ''.join(dl('%s04_Programas_microbit/baliza-%s.hex' % (DL, n), 'Baliza %s' % n.upper(), BALIZAS[k]['mb']) for k, n in zip(CIRCUITO, ('alfa', 'beta', 'gamma', 'delta', 'epsilon', 'zeta')))
 + dl(DL + '04_Programas_microbit/omega.hex', 'Estación OMEGA', 'MB-07 y MB-08')
 + ''.join(dl('%s04_Programas_microbit/brujula-equipo%d.hex' % (DL, q), 'Brújula equipo %d' % q, mb_brujula(q)) for q in range(1, 7))
 + dl(DL + '04_Programas_microbit/base.hex', 'Base USB', 'MB-16 (opcional)')
 + ''.join(dl('%s04_Programas_microbit/codigo_fuente/%s' % (DL, f), 'Código fuente: ' + f, 'MakeCode JavaScript') for f in ('brujula.ts', 'base.ts')) + '</div>'
 + P('El código de las balizas y de OMEGA contiene las soluciones: se entrega junto con la chuleta.')
 + h2('Impresión 3D')
 + P('Los archivos STL y OpenSCAD están en <a href="impresion-3d.html">Impresión 3D</a>, junto a cada pieza.')
)

# ------------------------------------------------------------------ portada
def portada():
    cards = ''.join('<a class="card%s" href="%s"><span class="card-ico">%s</span><span class="card-tag">%s</span><span class="card-t">%s</span><span class="card-d">%s</span></a>' % (
        '', f, icon(ic, 24), n, e(t), e(d)) for f, n, t, ic, d in SECCIONES)
    return ('<section class="hero"><div><p class="kicker">%s · ESERO Spain · ESA</p><h1>Código <em>Órbita</em></h1>'
            '<p class="tagline">&gt; eei.estado = "FUERA DE ÓRBITA"</p>'
            '<p class="lead">Una tormenta solar acaba de alcanzar la <b>Estación Espacial Internacional</b>. Su programa de órbita se ha borrado y, '
            'a 400 km sobre nuestras cabezas, la estación pierde altura.</p>'
            '<p class="lead">Antes de quedarse a oscuras, la tripulación lanzó a la Tierra siete fragmentos del código de rescate. Seis esperan en '
            'radiobalizas ocultas por el <b>Parque de las Ciencias de Granada</b>; el séptimo sigue atrapado tras una antena averiada. '
            'Solo los equipos de rescate, guiados por una brújula de radio micro:bit, pueden reunirlos y devolver la EEI a su órbita.</p>'
            '<p class="creditos">Una misión creada por el <b>Club Robótica Granada</b> para <b>ESERO Spain</b></p>'
            '<a class="btn" href="mision.html">%s Empezar la misión</a><a class="btn btn2" href="presentar.html">▶ Presentar (Live)</a><a class="btn btn2" href="%s" target="_blank" rel="noopener">%s Abrir la consola</a>'
            '<div class="stats"><span><b>%s</b>minutos</span><span><b>6</b>radiobalizas</span><span><b>≤ %d</b>equipos</span><span><b>16</b>micro:bit</span></div></div>'
            '<div class="hero-art">%s</div></section>'
            '<section class="panel home-sec"><h2>Contenidos</h2><p>Todo lo necesario para volver a hacer el taller: la historia, cómo funciona cada pieza, los programas, las piezas 3D y los documentos.</p>'
            '<div class="cards">%s</div></section>'
            '<section class="panel home-sec"><h2>Cómo usar esta web</h2><div class="tres">'
            '<div>%s<h3>Para entender el taller</h3><p>Empieza por «La misión» y «Cómo funciona»: en diez minutos tienes la visión completa.</p></div>'
            '<div>%s<h3>Para montarlo</h3><p>Balizas, brújula, OMEGA, programas e impresión 3D explican cada pieza con sus conexiones y archivos.</p></div>'
            '<div>%s<h3>Para el día del taller</h3><p>«Organizar la sesión» y la pantalla «Presentar» son lo que necesitáis en el Open Lab.</p></div></div></section>'
            ) % (CLUB, icon('cohete', 16), SIM, icon('externo', 16), DURACION.replace(' min', ''), MAX_EQUIPOS, svg.ventana(), cards,
                 icon('historia', 26), icon('cubo', 26), icon('equipo', 26))


# ------------------------------------------------------------------ PRESENTAR (modo Live para proyectar, sin soluciones)
PWA_HEAD = ('<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0b1a3a"><link rel="apple-touch-icon" href="img/icono/icono-192.png">'
            '<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>')
OFFLINE_JS = (';const VIDS=[...document.querySelectorAll("video source")].map(x=>x.getAttribute("src"));'
  'async function usarCache(){if(!("caches" in window))return;const c=await caches.open("co-videos");for(const v of document.querySelectorAll("video")){const src=v.querySelector("source").getAttribute("src");const r=await c.match(src);if(r){v.src=URL.createObjectURL(await r.blob());v.load()}}}'
  'document.getElementById("offl").onclick=async ev=>{const b=ev.target;try{b.textContent="Guardando…";const c=await caches.open("co-videos");for(const u of VIDS){if(!(await c.match(u)))await c.add(u)}'
  'const reg=await navigator.serviceWorker.ready;if(reg.active)reg.active.postMessage("precache");await usarCache();b.textContent="✔ Listo sin conexión"}catch(e){b.textContent="⚠ No se pudo guardar"}};usarCache();')

def presentar():
    rutas=''.join('<div class="eq"><b>Equipo %d</b><span class="rr">%s</span></div>' % (q, svg.ruta_chips(ruta(q))) for q in range(1, MAX_EQUIPOS + 1))
    pistas=''.join('<li>%s</li>' % e(x) for x in PISTAS_OMEGA)
    vid=lambda f,pos: '<video controls preload="metadata" playsinline poster="img/videos/%s"><source src="%s06_Videos/%s?v=2" type="video/mp4"></video>' % (pos, DL, f)
    S=[
     ('Inicio', '<div class="cols"><div><p class="kk">ESERO Spain · Club Robótica Granada</p><h1>Código <em>Órbita</em></h1><p class="tg">&gt; eei.estado = <span class="rojo">"FUERA DE ÓRBITA"</span></p><p class="big">Bienvenidos, equipos de rescate. En unos segundos empezamos…</p></div><div class="art">%s</div></div>' % svg.ventana()),
     ('Transmisión', '<p class="kk">⚠ Mensaje urgente</p><h2>Transmisión entrante desde la EEI</h2>' + vid('codigo-orbita-transmision.mp4','poster-transmision.jpg')),
     ('Misión', '<p class="kk">Vuestra misión</p><h2>Reunid los 7 fragmentos del programa</h2><div class="mis3">'
              '<div><div class="il">%s</div><b><i>6</i> radiobalizas</b><span>escondidas por el museo. Cada una guarda un fragmento.</span></div>'
              '<div><div class="il">%s</div><b><i>1</i> estación OMEGA</b><span>con la antena desconectada: 4 cables y 3 pistas.</span></div>'
              '<div><div class="il">%s</div><b><i>7</i> líneas de código</b><span>en la consola para devolver la EEI a su órbita.</span></div></div>'
              '<p class="big nota">📓 Llevad siempre el cuaderno de misión: allí apuntáis cada fragmento.</p>' % (svg.ilus_baliza(), svg.ilus_omega(), svg.ilus_codigo())),
     ('Brújula', '<p class="kk">Vuestro receptor de radio</p><h2>Cómo se usa la brújula</h2>' + svg.niveles() + '<ul class="big"><li>Más filas encendidas = más cerca de una baliza.</li><li>Cuando parpadean los 25 LED, estáis a 1 metro: <b>pulsad el botón grande</b>.</li><li>La pantalla muestra una <b>ORDEN</b> y un <b>NÚMERO</b>: apuntadlos.</li></ul>'),
     ('Recorrido', '<p class="kk">El circuito</p><h2>Cada equipo empieza en una baliza distinta</h2><div class="cols rec"><div class="art">%s</div><div class="eqs">%s<p class="mini">Siempre en el mismo sentido. Al terminar las 6, volved a la base.</p></div></div>' % (svg.circuito(), rutas)),
     ('Puestos', '<p class="kk">A bordo</p><h2>Puestos de la tripulación</h2><div class="roles4">'
              '<div><span class="ri">%s</span><b>Radar</b><span>Lleva la brújula y guía al equipo hacia la baliza.</span></div>'
              '<div><span class="ri">%s</span><b>Comandante</b><span>Apunta la ORDEN y el NÚMERO en el cuaderno.</span></div>'
              '<div><span class="ri">%s</span><b>Ingeniería</b><span>Conecta los 4 cables de la estación OMEGA.</span></div>'
              '<div><span class="ri">%s</span><b>Comunicaciones</b><span>Escribe el programa en la consola.</span></div></div>'
              '<div class="turno"><b>🔄 Turnaos en cada baliza:</b> el radar pasa la brújula al compañero, así todos hacéis todos los puestos.</div>'
              '<div class="turno adulto"><b>🧑‍🚀 Adulto acompañante:</b> mantiene al grupo unido, cuida el ritmo y las normas del museo. ¡La misión la resolvéis vosotros!</div>' % (icon('brujula', 46), icon('historia', 46), icon('enchufe', 46), icon('consola', 46))),
     ('Normas', '<p class="kk">Normas de vuelo</p><h2>Antes de salir</h2><ul class="big"><li>Caminad sin correr y siempre con vuestro adulto.</li><li>De las balizas solo se toca el botón grande.</li><li>Hablad bajito: el museo es de todos.</li><li>Seguid el orden de vuestro cuaderno.</li><li>Tenéis unos 22 minutos para las 6 balizas. ¡Suerte!</li></ul>'),
     ('Apuntar', '<p class="kk">Antes de salir</p><h2>Apuntad cada fragmento tal cual</h2><div class="apu"><div class="pant"><span class="lcdg">ORDEN: ???????<br>NUMERO: ??</span><small>La pantalla de la baliza</small></div><div class="flecha">➜</div><div class="cuad"><img src="img/presentar/cuaderno-baliza.jpg" alt="Página de una baliza en el cuaderno de misión"><small>Vuestro cuaderno: cada baliza tiene su recuadro</small></div></div>'
              '<ul class="big apul"><li>Copiad la <b>ORDEN</b> y el <b>NÚMERO</b> exactamente como salen en la pantalla: <b>una letra por casilla</b>, en mayúsculas.</li><li>No cambiéis nada: ni tildes, ni letras, ni números. En la consola tendréis que escribirlo igual.</li><li>Si hay un monitor en la baliza, pedidle el <b>sello</b>.</li></ul>'),
     ('Tiempo', '<p class="kk">Búsqueda en marcha</p><h2>Tiempo</h2><div class="crono"><div id="reloj">25:00</div><div class="cbtn pres"><button data-m="20">20 min</button><button data-m="25">25 min</button><button data-m="30">30 min</button><button data-m="35">35 min</button><button data-m="40">40 min</button><span class="cus"><input id="cMin" type="number" min="1" max="99" value="25" aria-label="Minutos"><button id="cSet">Fijar</button></span></div><div class="cbtn"><button id="cMenos">− 1 min</button><button id="cStart">▶ Iniciar</button><button id="cReset">↺ Reiniciar</button><button id="cMas">+ 1 min</button></div><p class="big" id="cMsg">Elegid el tiempo y pulsad «Iniciar» cuando salgan los equipos (tecla S).</p></div>'),
     ('OMEGA', '<p class="kk">De vuelta a la base</p><h2>Estación OMEGA: reparad la antena</h2><div class="cols"><div class="art">%s</div><div><p class="big">Unid cada borna de <b>arriba</b> con una de <b>abajo</b> usando los 4 cables.</p><ol class="big">%s</ol><div class="turno">⏳ <b>Solo hay 2 estaciones OMEGA.</b> Los dos primeros equipos en llegar las cablean; el resto espera su turno.</div></div></div>' % (svg.bornas(False), pistas)),
     ('Manual', '<p class="kk">Lo más importante del cuaderno · página 4</p><h2>El orden lo da el manual de vuelo</h2><div class="man"><div class="mv"><p class="mvt">MANUAL DE VUELO · ORDEN DE EJECUCIÓN</p>%s</div>'
              '<div><ol class="pasos3"><li><b>Cada equipo recoge los fragmentos en un orden distinto</b>, según su recorrido. ¡No pasa nada!</li><li><b>Leed cada paso del manual</b> y buscad qué fragmento encaja en él.</li><li><b>Escribidlo en esa línea</b> del programa y después copiadlo igual en la consola.</li></ol>'
              '<div class="ojo">⚠ No es el orden en que encontrasteis las balizas. Todos los equipos acaban con el mismo programa.</div></div></div>' % ''.join('<div class="mvl"><span class="mvn">%d</span><span class="mvx">%s</span><span class="mvc">eei.<i>______</i>(<i>__</i>);</span></div>' % (i + 1, e(m)) for i, m in enumerate(MANUAL))),
     ('Consola', '<p class="kk">Control de Misión</p><h2>Escribid el programa y transmitidlo</h2><ul class="big"><li>Escribid vuestro nombre y número de equipo.</li><li>Poned las 7 órdenes en el orden del <b>manual de vuelo</b> (página 4 del cuaderno), <b>no</b> en el orden en que encontrasteis las balizas.</li><li>Pulsad <b>Compilar y transmitir</b>. Si algo falla, la consola os dice qué línea revisar.</li></ul><p><a class="btn" href="%s" target="_blank" rel="noopener">Abrir la consola</a></p>' % SIM),
     ('Cierre', '<p class="kk">✔ Enlace restablecido</p><h2>Mensaje de la tripulación</h2>' + vid('codigo-orbita-mision-cumplida.mp4','poster-mision-cumplida.jpg')),
     ('Fin', '<div class="fin"><p class="kk" style="color:#4ee39a">Misión cumplida</p><h1>¡Gracias, equipo de <em>rescate</em>!</h1><p class="big">La EEI vuelve a estar en órbita. Recoged vuestros sellos y la insignia, y devolved la brújula.</p><p class="kk">Una misión creada por el Club Robótica Granada para ESERO Spain</p></div>'),
    ]
    secs=''.join('<section class="sl" data-t="%s">%s</section>' % (e(t), c) for t, c in S)
    dots=''.join('<button title="%s"></button>' % e(t) for t, c in S)
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Presentar · Código Órbita</title>'
     '<link rel="stylesheet" href="estilo.css">'+PWA_HEAD+'<style>'
     'body{overflow:hidden}.sl{position:fixed;inset:0;display:none;flex-direction:column;justify-content:center;padding:4vh 7vw 12vh;color:#fff}.sl.on{display:flex;animation:ap .5s ease}'
     '@keyframes ap{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}'
     '.sl::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,8,25,.72),rgba(3,8,25,.55) 60%,rgba(3,8,25,.75));z-index:-1}'
     '.sl h1{font:800 clamp(3rem,8vw,7rem)/1 system-ui,sans-serif;letter-spacing:-.03em;margin:.1em 0 .3em;color:#fff}.sl h1 em{font-style:normal;background:linear-gradient(90deg,#bfe3ff,#5aa9ff);-webkit-background-clip:text;background-clip:text;color:transparent}'
     '.sl h2{font:800 clamp(2rem,4.2vw,3.6rem)/1.1 system-ui,sans-serif;color:#fff;margin:.1em 0 .6em;display:block}.sl h2::before{display:none}'
     '.kk{font:700 clamp(.9rem,1.4vw,1.2rem) ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:#7cc4ff;margin:0}'
     '.tg{display:inline-block;font:700 1.2rem ui-monospace,monospace;background:rgba(10,30,70,.7);border:1px solid rgba(150,200,255,.35);padding:8px 14px;border-radius:9px;color:#cfe7ff}'
     '.big{font-size:clamp(1.2rem,2.2vw,2rem);line-height:1.45;color:#e3eeff;max-width:none}.big li{margin:.35em 0;max-width:none}.big b{color:#fff}'
     '.cols{display:grid;grid-template-columns:1fr 1fr;gap:4vw;align-items:center}.art svg{width:100%;height:auto;max-height:62vh}'
     '.sl>svg{width:100%;max-height:30vh;margin:1vh 0}'
     '.tres3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:2vw;margin:2vh 0}.tres3>div{background:rgba(10,26,58,.75);border:1px solid rgba(150,200,255,.35);border-radius:18px;padding:2.4vh 1.6vw;font-size:clamp(1rem,1.6vw,1.4rem);color:#cfe2ff}'
     '.tres3 b{display:block;font:800 clamp(1.6rem,3.4vw,3rem)/1.1 system-ui,sans-serif;color:#fff;margin-bottom:6px}'
     '.sl table{font-size:clamp(1rem,1.6vw,1.4rem);background:rgba(10,26,58,.75);border-radius:14px;overflow:hidden}.sl td:first-child{white-space:nowrap;color:#7cc4ff;font-weight:700}.sl td{color:#e3eeff;border-top:1px solid rgba(150,200,255,.2);background:none!important;padding:10px 16px}'
     '.sl video{width:min(100%,150vh);max-height:68vh;border-radius:14px;border:1px solid rgba(150,200,255,.4);background:#000;align-self:center}'
     '.crono{text-align:center}#reloj{font:800 clamp(6rem,22vw,18rem)/1 ui-monospace,Menlo,monospace;color:#fff;text-shadow:0 0 40px rgba(90,169,255,.5);letter-spacing:.02em}#reloj.amb{color:#ffd27a}#reloj.roj{color:#ff6b6b;animation:lat 1s infinite}@keyframes lat{50%{opacity:.55}}.cbtn{display:flex;gap:12px;justify-content:center;margin:2vh 0}.cbtn button{background:rgba(90,169,255,.18);border:1px solid rgba(150,200,255,.45);color:#fff;border-radius:12px;padding:12px 20px;font:700 18px ui-monospace,monospace;cursor:pointer}#cStart{background:linear-gradient(180deg,#3f8cf0,#1f63c6)}.tg{font-size:clamp(1.3rem,2.3vw,2.3rem)!important;padding:12px 20px!important;margin:.4em 0 .8em;white-space:nowrap}.sl:first-of-type .cols{grid-template-columns:1.35fr 1fr}.tg .rojo{color:#ff6b6b}.mis3{display:grid;grid-template-columns:repeat(3,1fr);gap:2vw;margin:1vh 0}.mis3>div{background:rgba(10,26,58,.78);border:1px solid rgba(150,200,255,.35);border-radius:18px;padding:1.4vh 1.2vw 2vh;text-align:center}.mis3 .il svg{width:100%;height:auto;max-height:27vh;border-radius:12px}.mis3 b{display:block;font:800 clamp(1.3rem,2.4vw,2.1rem)/1.1 system-ui,sans-serif;color:#fff;margin:1.2vh 0 .5vh}.mis3 b i{font-style:normal;color:#7cc4ff}.mis3 span{font-size:clamp(.95rem,1.4vw,1.25rem);color:#cfe2ff}.nota{text-align:center;margin-top:1.5vh}.rec{grid-template-columns:1.35fr 1fr}.rec .art svg{max-height:72vh}.eqs{display:flex;flex-direction:column;gap:1vh}.eq{display:flex;align-items:center;gap:1vw;background:rgba(10,26,58,.78);border:1px solid rgba(150,200,255,.3);border-radius:14px;padding:.8vh 1vw}.eq b{font:800 clamp(1rem,1.6vw,1.4rem) system-ui;color:#fff;min-width:6.5em}.rr{display:flex;gap:.5vw;align-items:center}.rc,.rc.ini{display:inline-flex;align-items:center;justify-content:center;width:clamp(30px,3vw,46px);height:clamp(30px,3vw,46px);border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#cfd5dd 60%,#a9b1bc);color:#0b1a3a;font:700 clamp(1rem,1.7vw,1.5rem) Georgia,serif}.rc.ini{background:radial-gradient(circle at 35% 30%,#bfe3ff,#5aa9ff 60%,#1f63c6);color:#fff;box-shadow:0 0 0 3px rgba(191,227,255,.5)}.rc+.rc::before{content:none}.mini{color:#9fc4f2;font-size:clamp(.9rem,1.2vw,1.1rem);margin-top:.5vh}.roles4{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5vw}.roles4>div{background:rgba(10,26,58,.8);border:1px solid rgba(150,200,255,.35);border-radius:18px;padding:2.4vh 1vw;text-align:center}.ri{display:inline-flex;width:clamp(70px,7vw,110px);height:clamp(70px,7vw,110px);border-radius:50%;align-items:center;justify-content:center;background:linear-gradient(135deg,#1f63c6,#5aa9ff);color:#fff;box-shadow:0 0 30px rgba(90,169,255,.5);margin-bottom:1.4vh}.roles4 b{display:block;font:800 clamp(1.3rem,2.2vw,2rem) system-ui;color:#fff;margin-bottom:.6vh}.roles4 span:not(.ri){font-size:clamp(1rem,1.45vw,1.3rem);color:#cfe2ff}.turno{margin-top:1.8vh;background:rgba(31,99,198,.35);border:1px solid rgba(150,200,255,.4);border-radius:14px;padding:1.2vh 1.4vw;font-size:clamp(1rem,1.6vw,1.45rem);color:#e3eeff}.turno.adulto{background:rgba(10,26,58,.7);margin-top:1vh}.turno b{color:#fff}@media (max-width:900px){.mis3,.roles4{grid-template-columns:1fr 1fr}}.apu{display:grid;grid-template-columns:1fr auto 2.2fr;gap:2vw;align-items:center;margin:1vh 0 2vh}.pant,.cuad{text-align:center}.pant small,.cuad small{display:block;color:#9fc4f2;margin-top:1vh;font-size:clamp(.9rem,1.3vw,1.15rem)}.lcdg{display:inline-block;background:#1b3f9e;color:#e8f2ff;font:700 clamp(1.2rem,2.3vw,2.2rem)/1.35 ui-monospace,Menlo,monospace;padding:2vh 1.6vw;border-radius:10px;border:6px solid #0c1f52;text-align:left;box-shadow:0 0 40px rgba(90,169,255,.35);white-space:nowrap}.flecha{font-size:clamp(2rem,4vw,4rem);color:#7cc4ff}.cuad img{width:100%;border-radius:12px;box-shadow:0 10px 40px rgba(0,0,0,.5)}.apul li{margin:.25em 0}.pres button{min-width:5.5em}.pres button.sel{background:linear-gradient(180deg,#3f8cf0,#1f63c6);border-color:#bfe3ff}.cus{display:inline-flex;gap:6px;align-items:center;margin-left:10px}.cus input{width:4.2em;font:700 18px ui-monospace,monospace;padding:9px 8px;border-radius:10px;border:1px solid rgba(150,200,255,.45);background:rgba(10,26,58,.85);color:#fff;text-align:center}.mv{background:rgba(10,26,58,.85);border:1px solid rgba(150,200,255,.4);border-radius:16px;padding:1.4vh 1.2vw}.mvt{font:800 clamp(.75rem,1vw,.95rem) ui-monospace,monospace;letter-spacing:.14em;color:#7cc4ff;margin:0 0 .8vh}.mvl{display:grid;grid-template-columns:2em 1fr auto;gap:.8vw;align-items:center;padding:.55vh 0;border-top:1px solid rgba(150,200,255,.15)}.mvn{font:800 clamp(1rem,1.5vw,1.4rem) ui-monospace,monospace;color:#7cc4ff;text-align:center}.mvx{font-size:clamp(.9rem,1.35vw,1.25rem);color:#e3eeff;line-height:1.3}.mvc{font:700 clamp(.8rem,1.15vw,1.05rem) ui-monospace,monospace;color:#9ff0c9;white-space:nowrap}.mvc i{font-style:normal;color:#5a6f94}.man{display:grid;grid-template-columns:1.45fr 1fr;gap:2.5vw;align-items:center}.pasos3{counter-reset:q;list-style:none;padding:0;margin:0}.pasos3 li{counter-increment:q;position:relative;padding:0 0 0 3.2em;margin:0 0 2vh;font-size:clamp(1.05rem,1.75vw,1.6rem);color:#e3eeff;line-height:1.35}.pasos3 li::before{content:counter(q);position:absolute;left:0;top:0;width:2.2em;height:2.2em;border-radius:50%;background:linear-gradient(135deg,#1f63c6,#5aa9ff);color:#fff;font:800 clamp(.95rem,1.4vw,1.3rem)/2.2em ui-monospace,monospace;text-align:center}.pasos3 b{color:#fff}.ojo{background:#ffd27a;color:#3a2a00;border-radius:14px;padding:1.6vh 1.4vw;font:700 clamp(1.05rem,1.7vw,1.55rem)/1.35 system-ui}.fin{text-align:center}.fin .big{margin:0 auto 3vh}'
     '.barra{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;gap:14px;padding:12px 22px;background:rgba(3,8,25,.78);border-top:1px solid rgba(150,200,255,.2);z-index:5;color:#cfe2ff;font:600 14px ui-monospace,monospace}'
     '.barra button{background:rgba(90,169,255,.18);border:1px solid rgba(150,200,255,.4);color:#fff;border-radius:8px;padding:8px 14px;font:700 14px ui-monospace,monospace;cursor:pointer}'
     '.dots{display:flex;gap:6px;margin:0 auto}.dots button{width:12px;height:12px;padding:0;border-radius:50%;background:rgba(255,255,255,.25)}.dots button.on{background:#5aa9ff}'
     '.barra a{color:#9fc4f2}@media (max-width:800px){.cols{grid-template-columns:1fr}}'
     '</style></head><body><div class="cielo"></div>__SECS__'
     '<nav class="barra"><a href="index.html">✕ Salir</a><button id="offl" title="Guardar la web y los vídeos para usarlos sin Internet">⬇ Sin conexión</button><button id="prev">◀</button><span id="tit"></span><div class="dots">__DOTS__</div><button id="next">▶</button><button id="fs">⛶ Pantalla completa</button></nav>'
     '<script>const sl=[...document.querySelectorAll(".sl")],dt=[...document.querySelectorAll(".dots button")];let i=0;'
     'function go(n){i=Math.max(0,Math.min(sl.length-1,n));sl.forEach((s,k)=>{s.classList.toggle("on",k===i);if(k!==i)s.querySelectorAll("video").forEach(v=>v.pause())});'
     'dt.forEach((d,k)=>d.classList.toggle("on",k===i));document.getElementById("tit").textContent=(i+1)+"/"+sl.length+" · "+sl[i].dataset.t;history.replaceState(null,"","#"+(i+1))}'
     'document.getElementById("prev").onclick=()=>go(i-1);document.getElementById("next").onclick=()=>go(i+1);dt.forEach((d,k)=>d.onclick=()=>go(k));'
     'document.getElementById("fs").onclick=()=>{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()};'
     'addEventListener("keydown",ev=>{if(ev.target.tagName==="VIDEO")return;if(["ArrowRight","PageDown"," "].includes(ev.key)){ev.preventDefault();go(i+1)}if(["ArrowLeft","PageUp"].includes(ev.key))go(i-1);if(ev.key==="f")document.getElementById("fs").click()});'
     'let cBase=1500,cT=1500,cRun=false,cLast=0,cAud=null;const R=document.getElementById("reloj"),M=document.getElementById("cMsg"),B=document.getElementById("cStart"),M0=M.textContent;'
     'function cDraw(){const m=Math.floor(Math.max(0,cT)/60),x=Math.floor(Math.max(0,cT)%60);R.textContent=String(m).padStart(2,"0")+":"+String(x).padStart(2,"0");R.className=cT<=60?"roj":(cT<=180?"amb":"")}'
     'function bip(){try{cAud=cAud||new AudioContext();[0,.35,.7].forEach(d=>{const o=cAud.createOscillator(),g=cAud.createGain();o.frequency.value=880;g.gain.value=.25;o.connect(g).connect(cAud.destination);o.start(cAud.currentTime+d);o.stop(cAud.currentTime+d+.2)})}catch(e){}}'
     'function cTick(now){if(!cRun)return;const dt=(now-cLast)/1000;cLast=now;const prev=cT;cT-=dt;if(prev>0&&cT<=0){cRun=false;B.textContent="▶ Iniciar";M.textContent="¡Tiempo! Todos los equipos a la base.";bip()}cDraw();if(cRun)requestAnimationFrame(cTick)}'
     'function cToggle(){cRun=!cRun;B.textContent=cRun?"⏸ Pausa":"▶ Iniciar";if(cRun){M.textContent="Los equipos buscan las balizas. Volved a la base cuando llegue a cero.";cLast=performance.now();requestAnimationFrame(cTick)}}'
     'B.onclick=cToggle;document.getElementById("cReset").onclick=()=>{cRun=false;cT=cBase;B.textContent="▶ Iniciar";cDraw()};function cFijar(m){m=Math.max(1,Math.min(99,parseInt(m)||25));cBase=m*60;cT=cBase;cRun=false;M.textContent=M0;B.textContent="▶ Iniciar";document.getElementById("cMin").value=m;document.querySelectorAll(".pres button[data-m]").forEach(b=>b.classList.toggle("sel",+b.dataset.m===m));cDraw()}document.querySelectorAll(".pres button[data-m]").forEach(b=>b.onclick=()=>cFijar(b.dataset.m));document.getElementById("cSet").onclick=()=>cFijar(document.getElementById("cMin").value);document.getElementById("cMas").onclick=()=>{cT+=60;cDraw()};document.getElementById("cMenos").onclick=()=>{cT=Math.max(0,cT-60);cDraw()};cFijar(25);'
     'addEventListener("keydown",ev=>{if(ev.key==="s"&&sl[i].dataset.t==="Tiempo")cToggle()});'
     'go((parseInt(location.hash.slice(1))||1)-1);'+OFFLINE_JS+'</script></body></html>') .replace('__SECS__', secs).replace('__DOTS__', dots)

# ------------------------------------------------------------------ plantilla
def plantilla(titulo, cuerpo, actual=None, desc='', secs=None, idioma=None):
    SECCIONES = secs or globals()['SECCIONES']
    nav = ''.join('<a href="%s"%s>%s</a>' % (f, ' class="on"' if f == actual else '', e(t if len(t) < 16 else {'Mission Control console': 'Console', 'Materials & shopping': 'Materials', 'Running the session': 'Session'}.get(t, t.split()[0]))) for f, n, t, ic, d in SECCIONES)
    nav += '<a href="presentar.html" style="background:linear-gradient(180deg,#3f8cf0,#1f63c6);color:#fff">▶ Presentar</a>'
    if idioma: nav += '<a href="%s" title="%s" style="border:1px solid rgba(150,200,255,.45)">%s</a>' % idioma
    if actual:
        side = '<p class="side-t">Misión</p><a href="index.html"><span class="n">⌂</span>Inicio</a>'
        for f, n, t, ic, d in SECCIONES:
            side += '<a href="%s" class="%s%s"><span class="n">%s</span>%s</a>' % (f, 'on' if f == actual else '', '', n, e(t))
        side += '<div class="sep"></div><a href="presentar.html"><span class="n">▶</span>Presentar (Live)</a>'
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
            '<link rel="stylesheet" href="estilo.css">'+PWA_HEAD+'</head><body><div class="cielo"></div>%s'
            '<header class="top"><a class="brand" href="index.html">%s CÓDIGO <em>ÓRBITA</em></a><button class="menu-btn" type="button" aria-label="Menú">☰</button>'
            '<nav class="topnav">%s</nav></header>%s'
            '<footer><div class="fin"><span>Taller creado por el <b><a href="%s">%s</a></b> para ESERO Spain (ESA) y el Parque de las Ciencias de Granada (Open Lab).</span>'
            '<span>© Pablo Moraga · %s · Material educativo con licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license">CC BY-NC 4.0</a> · '
            '<a href="%s">Código en GitHub</a></span></div>'
            '<p class="hint" style="color:#9fb6dc;padding:8px 4px">micro:bit es una marca de la Micro:bit Educational Foundation. ESA, ESERO e IKEA son marcas de sus propietarios; '
            'se citan solo para describir el material. Todas las ilustraciones, los diagramas y el fondo son originales, dibujados para esta web.</p></footer>'
            '<script src="app.js"></script></body></html>') % (
        e(titulo), e(desc), CLUB, svg.eei('eei-lado', 'l'), icon('globo', 22), nav, main, CLUB_URL, CLUB, CLUB, REPO)

# ------------------------------------------------------------------ construir
def escribir_pwa():
    import json
    man = {'name': 'Código Órbita · Club Robótica Granada', 'short_name': 'Código Órbita', 'start_url': './presentar.html', 'scope': './',
           'display': 'standalone', 'background_color': '#03060f', 'theme_color': '#0b1a3a', 'lang': 'es',
           'icons': [{'src': 'img/icono/icono-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'img/icono/icono-512.png', 'sizes': '512x512', 'type': 'image/png'}]}
    open(os.path.join(SALIDA, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False))
    pre = []
    for raiz, dirs, fs in os.walk(SALIDA):
        for fn in fs:
            rel = os.path.relpath(os.path.join(raiz, fn), SALIDA).replace(os.sep, '/')
            if rel.startswith('descargas/') or rel.startswith('en/descargas/') or rel in ('sw.js', '.nojekyll'): continue
            if rel.endswith(('.html', '.css', '.js', '.jpg', '.png', '.webmanifest', '.svg')): pre.append('./' + rel)
    pre += ['./descargas/03_Simulador/codigo-orbita-simulador.html', './', './simulador/', './en/']
    import hashlib
    ver = hashlib.md5(''.join(sorted(pre)).encode() + str(sum(os.path.getsize(os.path.join(SALIDA, x[2:])) for x in pre if os.path.exists(os.path.join(SALIDA, x[2:])))).encode()).hexdigest()[:10]
    sw = ('const V="co-%s";const PRE=%s;'
          'self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(PRE)).catch(()=>{}))});'
          'self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("co-")&&k!==V&&k!=="co-videos").map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});'
          'self.addEventListener("message",e=>{if(e.data==="precache")caches.open(V).then(c=>c.addAll(PRE)).catch(()=>{})});'
          'self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||r.headers.has("range")||new URL(r.url).origin!==location.origin)return;'
          'e.respondWith(fetch(r).then(res=>{if(res.ok&&!r.url.endsWith(".mp4")&&!r.url.endsWith(".zip")){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||(r.url.endsWith("/")?caches.match(r.url+"index.html"):null)).then(m=>m||(r.mode==="navigate"?caches.match("./index.html"):Response.error()))))});') % (ver, json.dumps(pre))
    open(os.path.join(SALIDA, 'sw.js'), 'w', encoding='utf-8').write(sw)

LEEME = '''CÓDIGO ÓRBITA · Taller del Club Robótica Granada para ESERO Spain (ESA)
Parque de las Ciencias de Granada · Open Lab

Web completa con todas las explicaciones: https://pablomoraga.github.io/codigo-orbita/

01_Documentos         Cuadernos de misión (uno por equipo, 1 a 6)
02_Infografias        Infografía y ficha técnica
03_Simulador          Consola de Control de Misión (funciona sin Internet; Chrome o Edge)
04_Programas_microbit Archivos .hex de las 16 micro:bit y código de brújula y base
05_Impresion3D        STL y OpenSCAD: balizas, brújula de satélite, tapas OMEGA, insignia

Los vídeos de inicio y cierre se descargan aparte desde la web (Descargas).
La chuleta del monitor y la guía completa llevan las soluciones y no se publican:
pídelas al Club Robótica Granada.

Licencia: CC BY-NC 4.0 · © Pablo Moraga · Club Robótica Granada
'''

def a_ingles(html):
    import contenido_en as CE
    for a, b in CE.UI_MAP: html = html.replace(a, b)
    html = re.sub(r'((?:href|src|poster)=")(img/|descargas/|simulador/|estilo\.css|app\.js|manifest\.webmanifest)', r'\1../\2', html)
    return html.replace('register("sw.js")', 'register("../sw.js")')

def construir_en(w):
    import contenido_en as CE
    svg.LANG = 'en'
    os.makedirs(os.path.join(SALIDA, 'en'), exist_ok=True)
    G = globals()
    C = CE.crear(G)
    w('en/index.html', a_ingles(plantilla('Code Orbit · Club Robótica Granada', CE.portada_en(G), None,
        'Club Robótica Granada workshop: radio beacons, micro:bit compasses and programming to rescue the ISS.', secs=CE.SECCIONES_EN, idioma=('../index.html', 'Versión en español', 'ES'))))
    for f, n, t, ic, d in CE.SECCIONES_EN:
        w('en/' + f, a_ingles(plantilla('%s · Code Orbit' % t, C[f], f, d, secs=CE.SECCIONES_EN, idioma=('../' + f, 'Versión en español', 'ES'))))
    pres = presentar()
    pres = pres.replace('06_Videos/codigo-orbita-transmision.mp4', '06_Videos/en/code-orbit-transmission.mp4').replace('06_Videos/codigo-orbita-mision-cumplida.mp4', '06_Videos/en/code-orbit-mission-accomplished.mp4')
    pres = pres.replace('img/videos/poster-transmision.jpg', 'img/videos/en/poster-transmission.jpg').replace('img/videos/poster-mision-cumplida.jpg', 'img/videos/en/poster-mission-accomplished.jpg')
    for es, en in zip(PISTAS_OMEGA, CE.PISTAS_EN): pres = pres.replace('<li>%s</li>' % e(es), '<li>%s</li>' % e(en))
    for es, en in zip(MANUAL, CE.MANUAL_EN): pres = pres.replace('<span class="mvx">%s</span>' % e(es), '<span class="mvx">%s</span>' % e(en))
    for a, b in CE.PRES_MAP: pres = pres.replace(a, b)
    w('en/presentar.html', a_ingles(pres))
    svg.LANG = 'es'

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
    import zipfile
    base = os.path.join(SALIDA, 'descargas')
    with zipfile.ZipFile(os.path.join(base, 'Codigo-Orbita-publico.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('Codigo-Orbita/00_LEEME.txt', LEEME)
        for raiz, dirs, fs in os.walk(base):
            for fn in sorted(fs):
                full = os.path.join(raiz, fn); rel = os.path.relpath(full, base)
                if rel.startswith('06_Videos') or fn.endswith('.zip') or fn == '00_LEEME.txt': continue
                z.write(full, 'Codigo-Orbita/' + rel)
    def w(name, s): open(os.path.join(SALIDA, name), 'w', encoding='utf-8').write(s)
    w('index.html', plantilla('Código Órbita · Club Robótica Granada', portada(), None,
                              'Taller del Club Robótica Granada: radiobalizas, brújulas micro:bit y programación para rescatar la EEI.', idioma=('en/index.html', 'English version', 'EN')))
    w('presentar.html', presentar())
    for f, n, t, ic, d in SECCIONES:
        w(f, plantilla('%s · Código Órbita' % t, CONTENIDO[f], f, d, idioma=('en/' + f, 'English version', 'EN')))
    construir_en(w)
    escribir_pwa()
    print('Web generada en', os.path.normpath(SALIDA), '·', len(SECCIONES) + 1, 'páginas')

if __name__ == '__main__':
    construir()

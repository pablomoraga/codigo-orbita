# -*- coding: utf-8 -*-
"""English version of the «Código Órbita» website (generated into _salida/web/en/).
The workshop materials themselves (mission notebooks, beacon screens, console) are in Spanish."""

BAL_EN = {
 'A': dict(lugar='Explora Room (at the entrance, outside the room)', corto='Explora Room',
           transmision='“This fragment is in the museum’s corner for its youngest explorers, aged 3 to 10: a locomotive moves, a city is built and you play with magnets. Its name is exactly what you are doing right now.”',
           dato='Hundreds of experiments are carried out on the ISS that would be impossible on Earth, because everything floats up there.'),
 'B': dict(lugar='EXPLORA the Museum Attic (at the entrance)', corto='Museum Attic',
           transmision='“We hid this fragment where things no longer used are kept: right at the top, under the museum roof, among old and strange objects. Can you guess what they were for?”',
           dato='Radio waves travel at the speed of light: 300,000 kilometres in a single second.'),
 'G': dict(lugar='Journey through the Human Body pavilion', corto='Human Body',
           transmision='“This fragment is on a journey that starts in a cell, goes through the skin, the heart and the lungs, and ends in the brain. On the way you will see a whale skeleton.”',
           dato='To stay strong, ISS astronauts exercise for about 2 hours a day.'),
 'D': dict(lugar='Exhibition “Titanic. Lessons from the great tragedy”', corto='Titanic',
           transmision='“This fragment is next to the most famous ship of its time, which sank on its maiden voyage in 1912. Look for its 12-metre model, longer than a bus.”',
           dato='On the night of the sinking, the Titanic called for help by radio and the Carpathia came to rescue the survivors.'),
 'E': dict(lugar='Exhibition “Touch the sky. Exploring space”', corto='Touch the Sky',
           transmision='“This fragment rests among meteorites that tell how the Solar System was born and suits of the first astronauts. Look for the museum exhibition about exploring space.”',
           dato='A suit for going outside the station is like a small spacecraft: it gives air and protects from cold, heat and the particles travelling through space.'),
 'Z': dict(lugar='Outdoors, near the Observation Tower', corto='Observation Tower',
           transmision='“This fragment is next to the highest point in the Park: a 50-metre tower with views of Sierra Nevada. Antennas are placed high up to reach far, but there is no need to go up: the beacon is near the tower.”',
           dato='The ISS flies about 8,000 times higher than this tower.'),
}
MANUAL_EN = ['No power, nothing works: first, charge the solar panels to the maximum.', 'Before speeding up, point the station along its path.', 'With the station well pointed, the engines are switched on.', 'The push of the engines lifts it up to the height of its orbit.', 'Once up there, adjust how fast it goes so it does not fall again.', 'Check the orbit is good by counting the laps it will make around the Earth each day.', 'Finally, restore communication with the Earth.']
PISTAS_EN = ['No wire joins two terminals of the same colour.', 'The top red one looks for the colour of the Sun.', 'The top blue one looks for the colour of Mars.']

SECCIONES_EN = [
 ('mision.html', '01', 'The mission', 'historia', 'The story: the ISS has lost its orbit and 7 program fragments must be collected.'),
 ('funcionamiento.html', '02', 'How it works', 'flujo', 'The phases of the workshop, the beacon circuit and the 30–40 minute timetable.'),
 ('balizas.html', '03', 'The beacons', 'baliza', 'The 6 radio beacons: where they are in the Park, what they show and how to build them.'),
 ('brujula.html', '04', 'The compass', 'brujula', 'Each team’s radio receiver, inside a 3D-printed mini satellite.'),
 ('omega.html', '05', 'OMEGA station', 'antena', 'The antenna challenge: 8 terminals, 4 wires and 3 clues. How the micro:bit detects the wires.'),
 ('consola.html', '06', 'Mission Control console', 'consola', 'The web page where teams type the program and bring the ISS back to orbit.'),
 ('programas.html', '07', 'micro:bit programs', 'chip', 'The 16 micro:bits, their .hex files, source code and radio.'),
 ('impresion-3d.html', '08', '3D printing', 'cubo', 'Beacon trays, compass case and OMEGA lids.'),
 ('sesion.html', '09', 'Running the session', 'equipo', 'Kit per team, crew roles, staff, routes, checklist and plan B.'),
 ('material.html', '10', 'Materials & shopping', 'material', 'Complete list of what to buy, print and prepare, with quantities.'),
 ('descargas.html', '11', 'Downloads', 'descarga', 'Mission notebooks, infographics, videos, console, programs and 3D parts.'),
]

UI_MAP = [
 ('<html lang="es">', '<html lang="en">'),
 ('<p class="side-t">Misión</p><a href="index.html"><span class="n">⌂</span>Inicio</a>', '<p class="side-t">Mission</p><a href="index.html"><span class="n">⌂</span>Home</a>'),
 ('<span class="n">▶</span>Presentar (Live)</a>', '<span class="n">▶</span>Present (Live)</a>'), ('register("sw.js").catch', 'register("sw.js").catch'),
 ('<p class="side-t">En esta página</p>', '<p class="side-t">On this page</p>'),
 ('<small>← ANTERIOR</small>', '<small>← PREVIOUS</small>'), ('<small>SIGUIENTE →</small>', '<small>NEXT →</small>'),
 ('▶ Presentar</a>', '▶ Present</a>'), ('aria-label="Menú"', 'aria-label="Menu"'),
 ('CÓDIGO <em>ÓRBITA</em></a>', 'CODE <em>ORBIT</em></a>'), ('<a href="index.html">Código Órbita</a> /', '<a href="index.html">Code Orbit</a> /'),
 ('<span>Taller creado por el <b>', '<span>Workshop created by <b>'),
 ('</a></b> para ESERO Spain (ESA) y el Parque de las Ciencias de Granada (Open Lab).</span>', '</a></b> for ESERO Spain (ESA) and the Parque de las Ciencias de Granada (Open Lab).</span>'),
 ('Material educativo con licencia', 'Educational material licensed'), ('deed.es', 'deed.en'), ('Código en GitHub', 'Code on GitHub'),
 ('micro:bit es una marca de la Micro:bit Educational Foundation. ESA, ESERO e IKEA son marcas de sus propietarios; se citan solo para describir el material. Todas las ilustraciones, los diagramas y el fondo son originales, dibujados para esta web.',
  'micro:bit is a trademark of the Micro:bit Educational Foundation. ESA, ESERO and IKEA are trademarks of their owners and are mentioned only to describe the material. All illustrations, diagrams and the background are original, drawn for this site.'),
 ('<p class="caja-t">', '<p class="caja-t">'),
]
CAJAS_EN = {'Idea': 'Tip', 'Atención': 'Warning', 'Para el equipo de monitores': 'For the staff', '¿Sabías que…?': 'Did you know…?', 'Necesitas': 'You need', 'Cuidado con': 'Watch out for'}

PRES_MAP = [
 ('<html lang="es">', '<html lang="en">'), ('<title>Presentar · Código Órbita</title>', '<title>Present · Code Orbit</title>'),
 ('data-t="Inicio"', 'data-t="Start"'), ('title="Inicio"', 'title="Start"'),
 ('<h1>Código <em>Órbita</em></h1><p class="tg">&gt; eei.estado = <span class="rojo">"FUERA DE ÓRBITA"</span></p><p class="big">Bienvenidos, equipos de rescate. En unos segundos empezamos…</p>',
  '<h1>Code <em>Orbit</em></h1><p class="tg">&gt; iss.status = <span class="rojo">"OUT OF ORBIT"</span></p><p class="big">Welcome, rescue teams. We start in a few seconds…</p>'),
 ('data-t="Transmisión"', 'data-t="Transmission"'), ('title="Transmisión"', 'title="Transmission"'),
 ('⚠ Mensaje urgente</p><h2>Transmisión entrante desde la EEI</h2>', '⚠ Urgent message</p><h2>Incoming transmission from the ISS</h2>'),
 ('data-t="Misión"', 'data-t="Mission"'), ('title="Misión"', 'title="Mission"'),
 ('Vuestra misión</p><h2>Reunid los 7 fragmentos del programa</h2>', 'Your mission</p><h2>Collect the 7 fragments of the program</h2>'),
 ('<b><i>6</i> radiobalizas</b><span>escondidas por el museo. Cada una guarda un fragmento.</span>', '<b><i>6</i> radio beacons</b><span>hidden around the museum. Each one keeps a fragment.</span>'),
 ('<b><i>1</i> estación OMEGA</b><span>con la antena desconectada: 4 cables y 3 pistas.</span>', '<b><i>1</i> OMEGA station</b><span>with its antenna disconnected: 4 wires and 3 clues.</span>'),
 ('<b><i>7</i> líneas de código</b><span>en la consola para devolver la EEI a su órbita.</span>', '<b><i>7</i> lines of code</b><span>in the console to bring the ISS back to orbit.</span>'),
 ('📓 Llevad siempre el cuaderno de misión: allí apuntáis cada fragmento.', '📓 Always carry your mission notebook: write every fragment in it.'),
 ('data-t="Brújula"', 'data-t="Compass"'), ('title="Brújula"', 'title="Compass"'),
 ('Vuestro receptor de radio</p><h2>Cómo se usa la brújula</h2>', 'Your radio receiver</p><h2>How to use the compass</h2>'),
 ('<li>Más filas encendidas = más cerca de una baliza.</li><li>Cuando parpadean los 25 LED, estáis a 1 metro: <b>pulsad el botón grande</b>.</li><li>La pantalla muestra una <b>ORDEN</b> y un <b>NÚMERO</b>: apuntadlos.</li>',
  '<li>More rows lit = closer to a beacon.</li><li>When all 25 LEDs blink, you are 1 metre away: <b>press the big button</b>.</li><li>The screen shows an <b>ORDEN</b> (order) and a <b>NUMERO</b> (number): write them down.</li>'),
 ('data-t="Recorrido"', 'data-t="Route"'), ('title="Recorrido"', 'title="Route"'),
 ('El circuito</p><h2>Cada equipo empieza en una baliza distinta</h2>', 'The circuit</p><h2>Each team starts at a different beacon</h2>'),
 ('<b>Equipo ', '<b>Team '), ('Siempre en el mismo sentido. Al terminar las 6, volved a la base.', 'Always in the same direction. After the 6 beacons, return to the base.'),
 ('data-t="Puestos"', 'data-t="Roles"'), ('title="Puestos"', 'title="Roles"'),
 ('A bordo</p><h2>Puestos de la tripulación</h2>', 'On board</p><h2>Crew roles</h2>'),
 ('<b>Radar</b><span>Lleva la brújula y guía al equipo hacia la baliza.</span>', '<b>Radar</b><span>Carries the compass and guides the team to the beacon.</span>'),
 ('<b>Comandante</b><span>Apunta la ORDEN y el NÚMERO en el cuaderno.</span>', '<b>Commander</b><span>Writes the ORDEN and NUMERO in the notebook.</span>'),
 ('<b>Ingeniería</b><span>Conecta los 4 cables de la estación OMEGA.</span>', '<b>Engineering</b><span>Connects the 4 wires of the OMEGA station.</span>'),
 ('<b>Comunicaciones</b><span>Escribe el programa en la consola.</span>', '<b>Communications</b><span>Types the program in the console.</span>'),
 ('<b>🔄 Turnaos en cada baliza:</b> el radar pasa la brújula al compañero, así todos hacéis todos los puestos.', '<b>🔄 Take turns at each beacon:</b> the radar passes the compass on, so everyone tries every role.'),
 ('<b>🧑‍🚀 Adulto acompañante:</b> mantiene al grupo unido, cuida el ritmo y las normas del museo. ¡La misión la resolvéis vosotros!', '<b>🧑‍🚀 Accompanying adult:</b> keeps the group together, minds the pace and the museum rules. The mission is yours to solve!'),
 ('data-t="Normas"', 'data-t="Rules"'), ('title="Normas"', 'title="Rules"'),
 ('Normas de vuelo</p><h2>Antes de salir</h2><ul class="big"><li>Caminad sin correr y siempre con vuestro adulto.</li><li>De las balizas solo se toca el botón grande.</li><li>Hablad bajito: el museo es de todos.</li><li>Seguid el orden de vuestro cuaderno.</li><li>Tenéis unos 22 minutos para las 6 balizas. ¡Suerte!</li></ul>',
  'Flight rules</p><h2>Before you go</h2><ul class="big"><li>Walk, don’t run, and always stay with your adult.</li><li>Only touch the big button on the beacons.</li><li>Speak quietly: the museum belongs to everyone.</li><li>Follow the order in your notebook.</li><li>You have about 22 minutes for the 6 beacons. Good luck!</li></ul>'),
 ('data-t="Apuntar"', 'data-t="Write down"'), ('title="Apuntar"', 'title="Write down"'),
 ('Antes de salir</p><h2>Apuntad cada fragmento tal cual</h2>', 'Before you go</p><h2>Write each fragment exactly as shown</h2>'),
 ('<small>La pantalla de la baliza</small>', '<small>The beacon screen</small>'), ('alt="Página de una baliza en el cuaderno de misión"><small>Vuestro cuaderno: cada baliza tiene su recuadro</small>', 'alt="A beacon page in the mission notebook"><small>Your notebook: each beacon has its own box (in Spanish)</small>'),
 ('<li>Copiad la <b>ORDEN</b> y el <b>NÚMERO</b> exactamente como salen en la pantalla: <b>una letra por casilla</b>, en mayúsculas.</li><li>No cambiéis nada: ni tildes, ni letras, ni números. En la consola tendréis que escribirlo igual.</li><li>Si hay un monitor en la baliza, pedidle el <b>sello</b>.</li>',
  '<li>Copy the <b>ORDEN</b> (order) and the <b>NUMERO</b> (number) exactly as they appear on the screen: <b>one letter per box</b>, in capitals.</li><li>Don’t change anything: no accents, letters or numbers. You will have to type it the same way in the console.</li><li>If there is an instructor at the beacon, ask for the <b>stamp</b>.</li>'),
 ('data-t="Tiempo"', 'data-t="Time"'), ('title="Tiempo"', 'title="Time"'),
 ('Búsqueda en marcha</p><h2>Tiempo</h2>', 'Search in progress</p><h2>Time</h2>'),
 ('aria-label="Minutos"><button id="cSet">Fijar</button>', 'aria-label="Minutes"><button id="cSet">Set</button>'),
 ('Elegid el tiempo y pulsad «Iniciar» cuando salgan los equipos (tecla S).', 'Choose the time and press “Start” when the teams leave (S key).'),
 ('⏳ <b>Solo hay 2 estaciones OMEGA.</b> Los dos primeros equipos en llegar las cablean; el resto espera su turno.', '⏳ <b>There are only 2 OMEGA stations.</b> The first two teams to arrive wire them up; the others wait their turn.'),
 ('<button id="cMenos">− 1 min</button><button id="cStart">▶ Iniciar</button><button id="cReset">↺ Reiniciar</button><button id="cMas">+ 1 min</button>',
  '<button id="cMenos">− 1 min</button><button id="cStart">▶ Start</button><button id="cReset">↺ Reset</button><button id="cMas">+ 1 min</button>'),
 ('De vuelta a la base</p><h2>Estación OMEGA: reparad la antena</h2>', 'Back at the base</p><h2>OMEGA station: repair the antenna</h2>'),
 ('Unid cada borna de <b>arriba</b> con una de <b>abajo</b> usando los 4 cables.', 'Connect each <b>top</b> terminal to a <b>bottom</b> one using the 4 wires.'),
 ('data-t="Manual"', 'data-t="Flight manual"'), ('title="Manual"', 'title="Flight manual"'),
 ('Lo más importante del cuaderno · página 4</p><h2>El orden lo da el manual de vuelo</h2>', 'The most important part of the notebook · page 4</p><h2>The flight manual sets the order</h2>'),
 ('MANUAL DE VUELO · ORDEN DE EJECUCIÓN', 'FLIGHT MANUAL · ORDER OF EXECUTION'),
 ('alt="Página 4 del cuaderno: manual de vuelo y programa de rescate"><small>Página 4 del cuaderno: manual de vuelo (izquierda) y programa (derecha)</small>', 'alt="Notebook page 4: flight manual and rescue program"><small>Notebook page 4: flight manual (left) and program (right), in Spanish</small>'),
 ('<li><b>Cada equipo recoge los fragmentos en un orden distinto</b>, según su recorrido. ¡No pasa nada!</li><li><b>Leed cada paso del manual</b> y buscad qué fragmento encaja en él.</li><li><b>Escribidlo en esa línea</b> del programa y después copiadlo igual en la consola.</li>',
  '<li><b>Each team collects the fragments in a different order</b>, depending on its route. That’s fine!</li><li><b>Read each step of the manual</b> and find which fragment fits it.</li><li><b>Write it on that line</b> of the program, then copy it exactly into the console.</li>'),
 ('⚠ No es el orden en que encontrasteis las balizas. Todos los equipos acaban con el mismo programa.', '⚠ It is not the order in which you found the beacons. Every team ends up with the same program.'),
 ('data-t="Consola"', 'data-t="Console"'), ('title="Consola"', 'title="Console"'),
 ('Control de Misión</p><h2>Escribid el programa y transmitidlo</h2><ul class="big"><li>Escribid vuestro nombre y número de equipo.</li><li>Poned las 7 órdenes en el orden del <b>manual de vuelo</b> (página 4 del cuaderno), <b>no</b> en el orden en que encontrasteis las balizas.</li><li>Pulsad <b>Compilar y transmitir</b>. Si algo falla, la consola os dice qué línea revisar.</li></ul>',
  'Mission Control</p><h2>Type the program and transmit it</h2><ul class="big"><li>Type your team name and team number.</li><li>Put the 7 orders in the order of the <b>flight manual</b> (page 4 of the notebook), <b>not</b> in the order you found the beacons.</li><li>Press <b>Compilar y transmitir</b> (compile and transmit). If something fails, the console tells you which line to check.</li></ul>'),
 ('>Abrir la consola</a>', '>Open the console</a>'),
 ('data-t="Cierre"', 'data-t="Closing"'), ('title="Cierre"', 'title="Closing"'),
 ('✔ Enlace restablecido</p><h2>Mensaje de la tripulación</h2>', '✔ Link restored</p><h2>Message from the crew</h2>'),
 ('data-t="Fin"', 'data-t="End"'), ('title="Fin"', 'title="End"'),
 ('Misión cumplida</p><h1>¡Gracias, equipo de <em>rescate</em>!</h1><p class="big">La EEI vuelve a estar en órbita. Recoged vuestros sellos y la insignia, y devolved la brújula.</p><p class="kk">Una misión creada por el Club Robótica Granada para ESERO Spain</p>',
  'Mission accomplished</p><h1>Thank you, <em>rescue</em> team!</h1><p class="big">The ISS is back in orbit. Collect your stamps and badge, and return the compass.</p><p class="kk">A mission created by Club Robótica Granada for ESERO Spain</p>'),
 ('>✕ Salir</a>', '>✕ Exit</a>'), ('title="Guardar la web y los vídeos para usarlos sin Internet">⬇ Sin conexión</button>', 'title="Save the site and videos to use them without Internet">⬇ Offline</button>'),
 ('>⛶ Pantalla completa</button>', '>⛶ Full screen</button>'),
 ('B.textContent="▶ Iniciar";M.textContent="¡Tiempo! Todos los equipos a la base.";', 'B.textContent="▶ Start";M.textContent="Time! All teams back to the base.";'),
 ('B.textContent=cRun?"⏸ Pausa":"▶ Iniciar";if(cRun){M.textContent="Los equipos buscan las balizas. Volved a la base cuando llegue a cero.";', 'B.textContent=cRun?"⏸ Pause":"▶ Start";if(cRun){M.textContent="Teams are searching for the beacons. Return to the base when it reaches zero.";'),
 ('cT=cBase;B.textContent="▶ Iniciar";', 'cT=cBase;B.textContent="▶ Start";'), ('cRun=false;B.textContent="▶ Iniciar";document.getElementById', 'cRun=false;B.textContent="▶ Start";document.getElementById'),
 ('sl[i].dataset.t==="Tiempo"', 'sl[i].dataset.t==="Time"'),
 ('b.textContent="Guardando…"', 'b.textContent="Saving…"'), ('b.textContent="✔ Listo sin conexión"', 'b.textContent="✔ Ready offline"'), ('b.textContent="⚠ No se pudo guardar"', 'b.textContent="⚠ Could not save"'),
]


def crear(G):
    globals().update(G)
    C = {}
    DLV = DL + '06_Videos/en/'
    def video(f, poster, pie):
        return ('<figure class="lamina oscura"><video controls preload="none" playsinline poster="img/videos/en/%s" style="width:100%%;border-radius:10px;display:block">'
                '<source src="%s%s" type="video/mp4"></video><figcaption>%s <a href="%s%s" download>Download the video</a></figcaption></figure>') % (poster, DLV, f, pie, DLV, f)
    note = caja('idea', P('This is the English version of the website. The workshop materials themselves (mission notebooks, beacon screens and the console) are in Spanish, as used at the Parque de las Ciencias de Granada.'), 'Note')
    def cj(kind, inner, title=None): return caja(kind, inner, title or {'idea': 'Tip', 'ojo': 'Warning', 'monitor': 'For the staff', 'sabias': 'Did you know…?', 'material': 'You need'}[kind])

    C['mision.html'] = (
     '<p class="intro">«Código Órbita» (Code Orbit) is a radio-search and programming workshop for families: each team, with an adult, explores the Parque de las Ciencias de Granada with a radio compass, finds 6 beacons, repairs an antenna and writes the program that brings the International Space Station (ISS) back to its orbit.</p>'
     '<div class="ficha"><span class="chip chip-b">%s %s</span><span class="chip">Up to %d teams</span><span class="chip">Ages 7 to 13 with an adult</span><span class="chip">Parque de las Ciencias · Open Lab</span></div>' % (icon('reloj', 14), DURACION, MAX_EQUIPOS)
     + note
     + h2('Opening video: the transmission')
     + P('To start the workshop, the instructor announces that the planned activity cannot go ahead: the crew of the Space Station has just sent an urgent message. Then this video is shown (1 min).')
     + video('code-orbit-transmission.mp4', 'poster-transmission.jpg', 'Emergency transmission from the ISS.')
     + cj('idea', P('Suggested line to introduce it: <i>“We had another workshop planned, but it can’t go ahead: the crew of the International Space Station has sent us an urgent message. Listen…”</i> The message is signed by the crew, with no name: better not to attribute it to a real astronaut.'))
     + h2('The story')
     + P('A solar storm has wiped out the program that controls the ISS orbit and the station is losing altitude. Before losing power, the crew split the rescue program into <b>7 fragments</b> and sent them by radio to Earth: <b>six</b> reached emergency radio beacons spread around the Park and <b>the seventh</b> got stuck in the OMEGA station, because its antenna has been disconnected.')
     + figsvg(svg.ventana(), 'The Moon and the Earth seen from an ISS window. Original illustration.')
     + h2('What to say in the briefing (≈ 3 min)')
     + '<div class="cita"><p>“The International Space Station is the largest laboratory we have built outside the Earth. It flies about 400 kilometres up, at about 28,000 km/h, and goes round the Earth every hour and a half. Astronauts from several countries live inside.</p>'
       '<p>A few minutes ago a solar storm — a huge cloud of particles thrown out by the Sun — wiped out the program that controls its orbit. Without it, the station is losing altitude.</p>'
       '<p>Before losing power, the crew split the rescue program into 7 fragments and sent them by radio to Earth. Six reached <b>emergency radio beacons</b> spread around the Park, like the ones ships and planes carry so they can be found. The seventh is stuck here, in the OMEGA station, because its antenna has been disconnected.</p>'
       '<p>Each team has a <b>compass</b> that doesn’t point north: it is a <b>radio receiver</b>. The closer you get to a beacon, the more lights come on. When they all blink, you are right next to it: press its button and write the fragment in your notebook. Then repair the OMEGA antenna and send the program from the console. The crew is counting on you.”</p></div>'
     + h2('The pieces of the story')
     + tabla(['In the workshop', 'In the story', 'In real life'], [
         ['Beacon (micro:bit, screen and button in a box)', 'Emergency radio beacon with a fragment', 'Ships, planes and mountaineers carry radio beacons so they can be located'],
         ['Compass (micro:bit in a mini satellite)', 'Rescue team’s radio receiver', 'Measures signal strength, like amateur radio “fox hunting”'],
         ['OMEGA station (8 terminals and 4 wires)', 'The ground station antenna', 'The micro:bit checks which terminals are connected (continuity test)'],
         ['Console (web page)', 'Mission Control', 'Telemetry calculated with real ISS orbit data']])
     + h2('What is learned')
     + '<div class="tres"><div>%s<h3>Radio</h3><p>The signal weakens with distance: the compass turns that strength into a radar of lights.</p></div>'
       '<div>%s<h3>Programming</h3><p>A program is a list of orders in a specific order. If the order is wrong, the station won’t rise.</p></div>'
       '<div>%s<h3>Circuits</h3><p>In OMEGA a wire closes a circuit and the micro:bit detects it. Deduction with clues, not guessing.</p></div>'
       '<div>%s<h3>The ISS</h3><p>Each beacon brings a real space fact: altitude, speed, astronaut exercise, spacesuits…</p></div></div>' % (icon('antena', 26), icon('consola', 26), icon('chip', 26), icon('globo', 26))
     + h2('Closing video: mission accomplished')
     + P('When the last team has brought the ISS back to orbit in the console, the closing video is shown (46 s): the station confirms the program, regains altitude and the crew thanks the rescue team.')
     + video('code-orbit-mission-accomplished.mp4', 'poster-mission-accomplished.jpg', 'Link restored: mission accomplished.')
     + cj('sabias', P('The ISS flies at about 400 km altitude and about 28,000 km/h: that is why it goes round the Earth about 16 times a day. Those real numbers are some of the program fragments (ALTITUD, VELOCIDAD, VUELTAS).')))

    rutas = [['%d' % n, mb_brujula(n), ' → '.join(BALIZAS[k]['nombre'] for k in ruta(n))] for n in range(1, MAX_EQUIPOS + 1)]
    C['funcionamiento.html'] = (
     '<p class="intro">Five linked phases. Everything starts and ends in the Open Lab; in between, teams explore the Park.</p>'
     + figsvg(svg.flujo(), 'The five phases of the mission.')
     + h2('Step by step')
     + ol(['<b>Briefing in the Open Lab.</b> The transmission video is shown. The instructor tells the story, assigns roles and gives each team its kit: mission notebook, map, pen and compass.',
           '<b>Search for the 6 beacons.</b> The compass lights more rows the closer it is to a beacon. At one metre all 25 LEDs blink. The team presses the beacon’s big button and the screen shows an <b>order</b> and a <b>number</b>, which they write in the notebook.',
           '<b>OMEGA station.</b> Back at the Open Lab, the team connects 4 wires to 8 terminals following 3 clues. When the antenna is correctly connected, the screen shows the seventh fragment.',
           '<b>Mission Control console.</b> The team types the 7 fragments in the order of the <b>flight manual</b> in their notebook and presses «Compilar y transmitir». If something fails, each line says what is wrong.',
           '<b>ISS in orbit!</b> The station returns to its orbit, the team sends a message to the crew and gets its certificate, stamps and badge.'])
     + cj('idea', P('The beacon letters (ALFA, BETA…) do <b>not</b> follow the program order. Teams must think which fragment goes in each step by reading the flight manual: that is the programming challenge.'))
     + h2('Where we are: the circuit around the Park')
     + P('The workshop takes place at the <b>Parque de las Ciencias de Granada</b> (Spain). The base is the <b>Open Lab</b>, where the OMEGA stations and the console are. The 6 beacons form a circuit through different areas of the museum and <b>each team starts at a different beacon</b>, always in the same direction, so they don’t meet.')
     + figsvg(svg.circuito(), 'Circuit diagram (not a scale map). “TEAM n” shows where team n starts.')
     + tabla(['Team', 'Compass', 'Route'], rutas)
     + P('With fewer teams, use notebooks 1, 2, 3… Usually not all 6 take part at once.')
     + h2('Timetable')
     + figsvg(svg.cronograma(), '', oscura=False)
     + tabla(['Minutes', 'Where', 'What happens'], [
         ['0–4', 'Open Lab', 'Transmission video (1 min), roles and kits'],
         ['4–26', 'Park', '6 beacons, about 3–4 min each including walking'],
         ['26–31', 'Open Lab', 'OMEGA station (2 stations)'],
         ['31–38', 'Open Lab', 'Console: program, the ISS returns to orbit, message and certificate'],
         ['38–40', 'Open Lab', '«Mission accomplished» video, stamps, badge and compass return']])
     + cj('monitor', P('Time is tight. <b>Staggered starts of 1–2 min</b> avoid queues at OMEGA and the console. At 25 min, the route instructor sends late teams back to the Open Lab and dictates any missing fragments.')))

    tarj = ''
    for k in CIRCUITO:
        b = BALIZAS[k]; t = BAL_EN[k]
        tarj += ('<article class="baliza"><div class="baliza-h"><span class="gr">%s</span><div><b>%s</b><span>%s · %s</span></div></div>'
                 '<div class="baliza-b"><p><span class="et">Where it is</span>%s</p><p><span class="et">Transmission and clue (notebook)</span><i>%s</i></p>'
                 '<p><span class="et">Space fact</span>%s</p></div></article>') % (
            b['griego'], b['nombre'], b['mb'], t['corto'], e(t['lugar']), e(t['transmision']), e(t['dato']))
    C['balizas.html'] = (
     '<p class="intro">Six radio beacons spread around the Parque de las Ciencias. Each one keeps a program fragment and sends a radio “heartbeat” every second so the compasses can find it.</p>'
     + '<div class="galeria">' + figsvg(svg.ilus_baliza(), 'A beacon: box with screen, name plate and arcade button.')
     + fig('img/piezas/bandeja.jpg', 'Printed parts of a beacon tray', 'Printed tray for each beacon: LCD frame, slot frame, button ring and name plate.') + '</div>'
     + h2('Where they are in the Park') + '<div class="balizas">' + tarj + '</div>'
     + cj('ojo', ul(['<b>Explora Room</b> is for children aged 3 to 10, with guided sessions: the beacon goes <b>at the entrance</b>, outside the room.',
                     '<b>EXPLORA the Museum Attic</b> has time slots: better at the entrance too.',
                     '<b>Touch the sky</b> is a temporary exhibition: check that it is still open and on which floor the beacon goes.',
                     '<b>Observation Tower</b>: outdoors, near the tower; no need to go up. It is the only outdoor beacon: if it rains, the instructor gives the fragment at the door.']), 'Watch out for')
     + h3('How to place them')
     + ul(['Agree the exact spots with the museum staff and write them in the instructor’s cheat sheet.', 'Between 0.8 and 1.3 m high, without blocking the way or touching exhibits.', 'At least 12–15 m apart, or with a wall in between, so the compasses don’t get confused.'])
     + h2('What a beacon does')
     + ol(['At rest the screen is off and the beacon sends its radio heartbeat <code>B:&lt;letter&gt;</code> every second.',
           'When the big button is pressed it shows ' + lcd('BALIZA ALFA', 'Fragmento:') + ' with a beep and the letter on the micro:bit matrix.',
           'After 2.5 s it shows the fragment for 20 s, on two fixed lines: ' + lcd('ORDEN: ???????', 'NUMERO: ??'),
           'It also sends it by radio (<code>C:A:&lt;order&gt;:&lt;number&gt;</code>): only compasses right next to the beacon store it.'])
     + h2('Build and wiring')
     + cj('material', ul(['IKEA GLIS box (lid with a slot for the screen and a hole for the button)', 'micro:bit V2 on a Keyestudio V2 shield', 'LCD 1602 I2C screen (HW-61)', 'Arcade button', 'USB power bank with low-current mode', 'Printed tray parts (see 3D printing)']))
     + figsvg(svg.conexiones_baliza(), 'Beacon wiring: screen to the IIC connector and button to pin 1.')
     + tabla(['Part', 'Connection', 'Notes'], [
         ['LCD screen', '<b>IIC</b> connector: 20→SDA, 19→SCL, V2→VCC, G→GND', '<b>V2 jumper on 5V</b>. Address 39 (0x27); if nothing shows, 63 (0x3F)'],
         ['Arcade button', '<b>Pin 1</b>: COM to <code>S</code>, NO to <code>G</code>', 'NC unused. The pin uses its internal resistor'],
         ['Power', 'USB power bank', 'With low-current mode, or it will switch itself off. Test it 30 min before']])
     + cj('sabias', P('Real radio beacons work the same way: they send a periodic signal and rescue teams find them by its strength. Those on ships and planes also send alerts via satellite.')))

    C['brujula.html'] = (
     '<p class="intro">Each team carries a micro:bit inside a 3D-printed mini satellite. It doesn’t point north: it is a <b>radio receiver</b> that measures how strong the heartbeat of the nearest beacon is.</p>'
     + '<div class="galeria">' + figsvg(svg.ilus_brujula(), 'Front: square A button, round B button and the LED matrix in radar mode.') + figsvg(svg.ilus_tapa(), 'Back cover with the Club Robótica Granada logo and «CÓDIGO ÓRBITA».') + '</div>'
     + h2('How to read the radar')
     + figsvg(svg.niveles(), 'From far to near: more rows lit. At about 1 m all 25 LEDs blink.')
     + P('The compass listens to the heartbeats of all beacons and keeps the strongest (with gentle smoothing so the level doesn’t jump). It turns the signal into rows: from −95 (far, 1 row) to −60 (near, 5 rows). Above −60 the whole matrix blinks: the beacon is there.')
     + h2('Buttons')
     + tabla(['Action', 'What it does'], [
         ['On power-up', 'Shows <code>EQ1</code>, <code>EQ2</code>… the team number'],
         ['<b>B</b>', 'Reviews the stored fragments: how many and which (extra; erased when switched off)'],
         ['<b>A + B</b>', 'Shows the team number'], ['Touch the <b>logo</b>', 'Shows the letter of the nearest beacon and the signal, for calibration'],
         ['At the end', 'If the base is connected, only the compass of the team that validated celebrates with hearts and a tune, and shows its message']])
     + cj('idea', P('Fragments are always written in the <b>notebook</b>. The compass storing them is an extra: if it switches off, nothing is lost.'))
     + h2('The mini-satellite case')
     + '<div class="galeria">' + fig('img/piezas/sat_frontal.jpg', 'Satellite front', 'Front with solar panels, antenna and «esero».') + fig('img/piezas/sat_cuerpo.jpg', 'Satellite body', 'Body: frame with 6 side ribs.') + fig('img/piezas/sat_tapa.jpg', 'Satellite cover', 'Cover: the same for all teams.') + '</div>'
     + ul(['<b>Body + cover</b>, closed with 4 M3 × 10 screws. The cover has the Club Robótica Granada logo and «CÓDIGO ÓRBITA» engraved.',
           'The micro:bit <b>press-fits</b> into the front frame, held by 6 side ribs. The A and B buttons stick out 0.8 mm through their holes and are pressed directly.',
           'The battery holder sits in the cover’s cradle. The cover is keyed: it only closes with the antenna at the top.',
           'Before printing the body, print <code>satelite_prueba.stl</code> to check the fit with your micro:bit.'])
     + P('Printing details in <a href="impresion-3d.html">3D printing</a>.'))

    C['omega.html'] = (
     '<p class="intro">The seventh fragment is in the Open Lab, stuck in the OMEGA station because its antenna has been disconnected. There are <b>2 identical stations</b> to avoid queues. OMEGA does not use radio: it only checks the connections.</p>'
     + '<div class="galeria">' + figsvg(svg.ilus_omega(), 'A team half-way: 2 wires in and the screen asks for the missing ones.') + fig('img/piezas/omega_montaje.jpg', 'OMEGA lids on the box', 'The two printed lids on the 140 × 105 mm watertight box.') + '</div>'
     + h2('The antenna challenge')
     + P('The team gets <b>4 wires</b> and must connect each top terminal to a bottom one. The notebook has the repair protocol:')
     + '<ol class="pasos">%s</ol>' % ''.join('<li>%s</li>' % e(x) for x in PISTAS_EN)
     + figsvg(svg.bornas(False), 'The 8-terminal console: 4 on top and 4 at the bottom, each with its micro:bit pin.')
     + P('With the three clues there is <b>only one solution</b> (checked against all 24 combinations). It is about deducing, not trying at random: children can ask themselves what colour the Sun is and what colour Mars is.')
     + h3('The screen is the scoreboard')
     + tabla(['Situation', 'Screen (in Spanish)'], [
         ['No wires', lcd('ANTENA OMEGA', 'Poned 4 cables')],
         ['A wire joins two terminals in the same row, or a terminal has two wires', lcd('CABLE MAL PUESTO', 'Une arriba-abajo')],
         ['Wires missing', lcd('Cables: 2/4', 'Faltan cables')],
         ['4 wires, not all correct', lcd('CANALES OK: 2/4', 'Revisad pistas') + ' with a beep'],
         ['Solved!', lcd('ORDEN: ???????', 'NUMERO: ??') + ' (the seventh fragment) and a tune plays']])
     + P('The team writes the fragment in its notebook. Between teams the 4 wires are removed and the screen returns to «ANTENA OMEGA».')
     + h2('How the micro:bit knows which terminals are connected')
     + figsvg(svg.escaneo(), '')
     + ol(['Each terminal goes with <b>a single wire</b> to the <b>S</b> pin of a micro:bit pin. Never to V or G.',
           'All pins “listen” with their internal pull-up enabled, so they read 1.',
           'The micro:bit sets one pin to 0 at a time and checks which other pins drop to 0: those are linked by a wire.',
           'It repeats with the 8 pins and builds a connection map. It checks it 3 times in a row before giving the result, to avoid false contacts.'])
     + cj('ojo', P('No pin is ever set to 1, so <b>a short circuit is impossible</b>, whatever they connect. It is a continuity test, like a multimeter’s.'))
     + h2('Build')
     + tabla(['Top row', 'Pin', 'Bottom row', 'Pin'], [[svg.COL_EN[ARRIBA[i][0]], ARRIBA[i][1], svg.COL_EN[ABAJO[i][0]], ABAJO[i][1]] for i in range(4)])
     + ul(['140 × 105 mm watertight box with two printed lids: on top the 8-terminal console (7.5 mm holes) and below the LCD frame with «esero». The lids are also drilling templates.',
           'Inside: micro:bit V2 on a Keyestudio shield, LCD on the IIC connector (V2 jumper on 5V), powered by USB power bank or the shield’s jack.',
           'Each terminal: solder lug under the nut → wire → female Dupont to the <b>S</b> pin of its pin.',
           'Free pins chosen: 1, 2, 8, 9, 13, 14, 15 and 16. Not used: 0 (speaker), 3, 4, 6, 7 and 10 (LED matrix), 5 and 11 (buttons), 12 (reserved), 19 and 20 (screen I2C).'])
     + P('The solution is not published on the website: it is in the instructor’s cheat sheet, handed out separately by the organisers.'))

    C['consola.html'] = (
     '<p class="intro">The Mission Control console is a web page that works without Internet. It simulates ISS telemetry with real orbit data: the globe, the ground track, altitude and speed. Its interface is in Spanish.</p>'
     + '<p><a class="btn" href="%s" target="_blank" rel="noopener">%s Open the console</a> <a class="btn btn2" style="color:var(--deep);border-color:var(--line)" href="%s03_Simulador/codigo-orbita-simulador.html" download>%s Download for offline use</a></p>' % (SIM, icon('externo', 16), DL, icon('descarga', 16))
     + fig('img/capturas/sim-inicio.jpg', 'Console at the start: ISS out of orbit', 'At the start: “out of orbit” alarm and team identification.', 'lamina captura')
     + h2('How to use it')
     + ol(['Chrome or Edge in full screen, on 1 or 2 computers in the Open Lab.', 'The team types its <b>name</b> and chooses its <b>team number (1–6)</b>, which is in its notebook.',
           'It types the 7 lines <code>eei.ORDEN(number);</code> in the order of the flight manual and presses <b>Compilar y transmitir</b>.',
           'If something fails, each line explains: order that doesn’t exist, order in the wrong step or wrong number. From the 2nd attempt “Pedir ayuda a Control” (ask Control for help) appears. Lower case and accents are accepted.',
           'With the correct program the ISS returns to orbit, the team sends a message to the crew and its certificate appears.'])
     + fig('img/capturas/sim-error.jpg', 'Console with error diagnosis', 'If something fails, each line explains what is wrong (the code is blurred so as not to give away the solution).', 'lamina captura')
     + fig('img/capturas/sim-exito.jpg', 'ISS in nominal orbit', 'Orbit recovered! Link restored and message to the crew.', 'lamina captura')
     + h2('Instructor panel')
     + P('Opens with <code>Ctrl + Shift + M</code> or a triple click on «ESA». From there: new mission, sound, demo, show the solution, connect the USB base (MB-16, optional) and <b>«Probar con las 6 brújulas»</b> (test with the 6 compasses) to check the radio.')
     + cj('idea', P('The base (MB-16) is optional: a micro:bit connected by USB to the console computer. With it, when the program is validated, the team’s compass celebrates and shows its message. The connection uses Web Serial, so Chrome or Edge is required.')))

    hex_rows = []
    for k in CIRCUITO:
        b = BALIZAS[k]; n = b['nombre'].lower().replace('é', 'e')
        hex_rows.append([b['mb'], 'Beacon %s' % b['nombre'], '<a href="%s04_Programas_microbit/baliza-%s.hex" download>baliza-%s.hex</a>' % (DL, n, n)])
    hex_rows.append(['MB-07 and MB-08', 'OMEGA stations 1 and 2', '<a href="%s04_Programas_microbit/omega.hex" download>omega.hex</a>' % DL])
    for q in range(1, 7):
        hex_rows.append([mb_brujula(q), 'Compass of team %d' % q, '<a href="%s04_Programas_microbit/brujula-equipo%d.hex" download>brujula-equipo%d.hex</a>' % (DL, q, q)])
    hex_rows.append(['MB-15', 'Spare compass', 'the one of the team whose compass fails'])
    hex_rows.append(['MB-16', 'Console USB base (optional)', '<a href="%s04_Programas_microbit/base.hex" download>base.hex</a>' % DL])
    C['programas.html'] = (
     '<p class="intro">The workshop uses <b>16 micro:bit V2</b>. All programs are made with MakeCode (JavaScript) and are loaded by dragging a <code>.hex</code> file.</p>'
     + h2('The 16 micro:bits') + tabla(['No.', 'Role', 'Program'], hex_rows)
     + cj('idea', P('Label each board with its number (MB-01 … MB-16) with masking tape. If something fails, you know at once which program it has.'))
     + h2('Loading a program')
     + ol(['Connect the micro:bit to the computer by USB, <b>with the shield unpowered</b>.', 'A drive called <b>MICROBIT</b> appears.', 'Drag its <code>.hex</code> onto it. The board light blinks while copying and the micro:bit restarts by itself.'])
     + h2('Changing a board’s data')
     + P('Open the source code in <a href="https://makecode.microbit.org/" target="_blank" rel="noopener">MakeCode</a> (JavaScript tab, paste the code). Beacons also need the I2C LCD1602 screen extension.')
     + ul(['<b>Beacon</b>: change only the first 4 lines (<code>NOMBRE</code>, <code>LETRA</code>, <code>PALABRA</code>, <code>NUMERO</code>).', '<b>Compass</b>: change <code>EQUIPO</code> (1 to 6). The thresholds <code>UMBRAL_CERCA</code> (−60) and <code>UMBRAL_GUARDAR</code> (−65) are adjusted when calibrating.'])
     + P('The source code of the compass and the base is in <a href="descargas.html">Downloads</a>. The beacon and OMEGA code contains the solutions and is handed out with the cheat sheet.')
     + h2('Radio') + figsvg(svg.radio(), '', oscura=False)
     + tabla(['Group', 'Band', 'Power', 'Compass: “here”', 'Compass: store'], [[str(RADIO['grupo']), str(RADIO['banda']), RADIO['potencia'], 'signal &gt; %d' % RADIO['cerca'], 'signal &gt; %d' % RADIO['guardar']]])
     + ul(['<code>B:&lt;letter&gt;</code> heartbeat of each beacon, every second.', '<code>C:&lt;letter&gt;:&lt;order&gt;:&lt;number&gt;</code> fragment, when the button is pressed.', '<code>OK:&lt;team&gt;</code> and <code>M:&lt;team&gt;:&lt;text&gt;</code> from the base at the end: only that team’s compass shows them.'])
     + cj('monitor', P('<b>Calibration in the museum, with visitors around:</b> 1 m from each beacon, touch the compass logo. If it shows less than −60, recompile the compasses with lower thresholds.')))

    C['impresion-3d.html'] = (
     '<p class="intro">All parts are original OpenSCAD designs, with their editable <code>.scad</code> and ready-to-print <code>.stl</code> files.</p>'
     + h2('Beacon tray') + fig('img/piezas/bandeja.jpg', 'Beacon tray parts', 'LCD frame, shield slot frame, button ring and name plate.')
     + ul(['LCD frame: 92 × 52 mm, 72.4 × 25.4 mm window, holes at 75 × 31 mm, round-head M3 screws.', 'Shield slot frame: cut in the box lid of 61.3 × 13.8 mm.', 'One tray per beacon: the plate carries its name.'])
     + '<div class="descargas">' + ''.join(dl('%s05_Impresion3D/balizas/bandeja_baliza_%s.stl' % (DL, n), 'Tray %s' % n.upper(), 'STL') for n in ('alfa', 'beta', 'gamma', 'delta', 'epsilon', 'zeta')) + dl(DL + '05_Impresion3D/balizas/marcos_baliza.scad', 'Editable design', 'OpenSCAD') + '</div>'
     + h2('Compass: mini satellite')
     + '<div class="galeria">' + fig('img/piezas/sat_prueba.jpg', 'Test piece', 'Test piece: front only, to check the fit.') + fig('img/piezas/sat_tapa_int.jpg', 'Inside of the cover', 'Inside of the cover: battery cradle and posts.') + '</div>'
     + ol(['Print <code>satelite_prueba.stl</code> and test your micro:bit. If it is too tight or too loose, adjust the <code>RIB_I</code> parameter in the <code>.scad</code>.', 'Print <code>satelite_cuerpo.stl</code> and <code>satelite_tapa.stl</code> as oriented in the files.', 'The text and logo of the cover are engraved 0.4 mm deep.', 'Close with 4 M3 × 10 screws.'])
     + cj('idea', P('For a clean engraving on the cover, enable “bridges” in the slicer and slow down the first layer a little. The <code>.scad</code> needs <code>logo_crg.scad</code> in the same folder.'))
     + '<div class="descargas">' + dl(DL + '05_Impresion3D/brujula_satelite/satelite_cuerpo.stl', 'Body', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_tapa.stl', 'Cover', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_prueba.stl', 'Test piece', 'STL') + dl(DL + '05_Impresion3D/brujula_satelite/satelite_brujula.scad', 'Editable design', 'OpenSCAD') + dl(DL + '05_Impresion3D/brujula_satelite/logo_crg.scad', 'Club logo', 'OpenSCAD') + '</div>'
     + h2('OMEGA station lids')
     + '<div class="galeria">' + fig('img/piezas/omega_bornas.jpg', '8-terminal lid', '8-terminal console (104 × 44 × 3 mm): 7.7 mm holes for 7.5 mm terminals.') + fig('img/piezas/omega_lcd.jpg', 'LCD frame', 'LCD frame with «esero» (84 × 42 × 3 mm).') + '</div>'
     + '<div class="descargas">' + dl(DL + '05_Impresion3D/omega/omega_tapa_bornas.stl', 'Terminal lid', 'STL') + dl(DL + '05_Impresion3D/omega/omega_tapa_lcd.stl', 'LCD frame', 'STL') + dl(DL + '05_Impresion3D/omega/tapas_omega.scad', 'Editable design', 'OpenSCAD') + dl(DL + '05_Impresion3D/insignia/insignia.scad', 'Mission badge', 'OpenSCAD') + '</div>')

    C['sesion.html'] = (
     '<p class="intro">Everything you need to organise a session: what each team receives, who does what and what to check before starting.</p>'
     + h2('What to give each team')
     + tabla(['Item', 'Notes'], [
         ['<b>Mission notebook</b>', '4 A4 pages printed double-sided and stapled (2 sheets), in Spanish. Each team has its own, with its route. P. 1: situation report, compass and roles. Pp. 2–3: the 6 beacons with boxes and stamps. P. 4: OMEGA, flight manual and the 7 program lines'],
         ['<b>Park map</b>', 'The museum’s official map, with the 6 places marked (not numbered: the order is in the notebook)'],
         ['<b>Pen</b>', 'One per team'], ['<b>Compass</b>', 'The one with its number: team 1 = MB-09 … team 6 = MB-14. Hand it over switched on: it shows EQ1, EQ2…']])
     + '<div class="docprev">' + ''.join('<a href="%s01_Documentos/codigo-orbita-cuadernos-de-mision.pdf" target="_blank" rel="noopener"><img src="img/docs/cuadernos-de-mision-p%d.jpg" alt="Mission notebook, page %d" loading="lazy"></a>' % (DL, i, i) for i in range(1, 5)) + '</div>'
     + h2('Crew roles') + P('They take turns at each beacon, so everyone tries every role:')
     + '<div class="tres"><div>%s<h3>Radar</h3><p>Carries the compass and guides the team.</p></div><div>%s<h3>Commander</h3><p>Writes the fragments in the notebook.</p></div><div>%s<h3>Engineering</h3><p>Connects the OMEGA wires.</p></div><div>%s<h3>Communications</h3><p>Types the program in the console.</p></div></div>' % (icon('brujula', 26), icon('historia', 26), icon('antena', 26), icon('consola', 26))
     + P('<b>Accompanying adult:</b> keeps the group together at a good pace and makes sure museum rules are followed. Under each clue there is, in small print, the exact location in case they get stuck. The children carry the compass and the notebook.')
     + h2('Staff') + tabla(['Instructor', 'Where', 'Task'], [['M1', 'Open Lab', 'Briefing, console and closing'], ['M2 and M3', 'Route', 'Spread among the beacons'], ['M4 (recommended)', 'Open Lab', 'OMEGA stations']])
     + P('At least 3 instructors. Each carries a printed copy of the instructor’s cheat sheet (solutions, routes and troubleshooting). The cheat sheet and the full guide are not published on the website: ask Club Robótica Granada for them.')
     + h2('Checklist') + h3('The day before')
     + ul(['Programs loaded and micro:bits labelled (MB-01 to MB-16).', 'Charged power banks and spare batteries.', 'Radio calibration in the museum.', 'Spots agreed with the staff.', 'Notebooks printed double-sided and stapled; maps marked.', 'Cheat sheet printed for each instructor.', 'Console tested; on the Present screen press “Offline” to save the site and the videos.'])
     + h3('30 minutes before') + ul(['Beacons placed: press each one and check the screen.', '6 compasses on (EQ1…EQ6).', 'OMEGA without wires.', 'Console on “Nueva misión” (new mission).', 'Kits, stamps and badges.'])
     + h2('Plan B') + tabla(['Problem', 'Solution'], [
         ['A compass fails', 'MB-15 with that team’s program; the fragments are still in the notebook'], ['A beacon fails', 'The instructor dictates the order and the number (cheat sheet)'],
         ['OMEGA doesn’t respond', 'The instructor gives the fragment after checking the team has solved the clues'], ['The console fails', 'Validate the notebook with the cheat sheet solution and give the certificate'],
         ['It rains', 'ZETA is the only outdoor beacon: the instructor gives the fragment at the door']]))

    C['material.html'] = (
     '<p class="intro">Everything needed to build the full workshop for 6 teams. Quantities include the spare compass.</p>'
     + cj('idea', P('With fewer teams you can make fewer compasses (one per team + 1 spare). The 6 beacons and 2 OMEGA stations are always needed.'))
     + h2('Electronics') + tabla(['Item', 'Quantity', 'What for'], [
         ['micro:bit V2', '<b>16</b>', '6 beacons, 2 OMEGA, 6 compasses, 1 spare and 1 USB base (optional)'],
         ['Keyestudio Sensor Shield V2 for micro:bit', '<b>8</b>', '6 beacons + 2 OMEGA'], ['LCD 1602 screen with I2C module (HW-61)', '<b>8</b>', '6 beacons + 2 OMEGA'],
         ['Arcade button (24 or 30 mm)', '<b>6</b>', 'One per beacon. The printed ring adapts to the size in the .scad'],
         ['Banana plug terminals (7.5 mm hole in the lid)', '<b>16</b>', '8 per OMEGA: 2 green, 2 red, 2 yellow and 2 blue per station'],
         ['Wires with banana plugs on both ends', '<b>8</b>', '4 per OMEGA station'], ['Female Dupont wires (and solder lugs for the terminals)', '<b>16</b>', 'One per terminal, to the S pin of its pin'],
         ['Dupont wires for the LCD (4 wires)', '<b>8</b> sets', 'Screen to the shield’s IIC connector'],
         ['USB power bank with low-current mode', '<b>8</b>', '6 beacons + 2 OMEGA (OMEGA can also use the shield’s jack)'],
         ['2 × AAA battery holder for micro:bit', '<b>7</b>', '6 compasses + 1 spare'], ['AAA batteries', '<b>14</b> + spares', '2 per compass'], ['USB cable for micro:bit', '1–2', 'Loading programs and connecting the base']])
     + h2('Boxes and screws') + tabla(['Item', 'Quantity', 'What for'], [
         ['IKEA GLIS box', '<b>6</b>', 'One per beacon (the lid is cut for the screen and the button)'], ['140 × 105 mm watertight box', '<b>2</b>', 'OMEGA stations'],
         ['M3 × 10 mm screws (self-tapping)', '<b>28</b>', '4 per compass × 7'], ['Round-head M3 screws with nuts', '<b>32</b>', '4 per LCD screen × 8']])
     + h2('3D printing') + tabla(['Part', 'Quantity', 'File'], [
         ['Beacon tray (LCD frame, slot frame, ring and plate)', '<b>6</b>', 'one per beacon: bandeja_baliza_alfa … zeta.stl'], ['Compass: body + cover', '<b>7</b>', 'satelite_cuerpo.stl and satelite_tapa.stl'],
         ['Satellite test piece', '1', 'satelite_prueba.stl (before printing the 7)'], ['8-terminal lid + LCD frame', '<b>2</b> sets', 'omega_tapa_bornas.stl and omega_tapa_lcd.stl'], ['Mission badges (optional)', 'one per participant', 'insignia.scad']])
     + P('Details and downloads in <a href="impresion-3d.html">3D printing</a>.')
     + h2('Stationery and room') + tabla(['Item', 'Quantity', 'Notes'], [
         ['Mission notebook (4 A4 pages double-sided, stapled)', '<b>1 per team</b>', 'Each team number has its own notebook, with its route'], ['Official Park map with the 6 places marked', '1 per team', 'Not numbered: the order is in the notebook'],
         ['Pens', '1 per team', ''], ['Stamps for the beacons', '1 per route instructor', 'Optional'], ['Instructor’s cheat sheet', '1 per instructor', 'Not on the website: ask Club Robótica Granada'],
         ['Masking tape and marker', '1', 'Label the micro:bits MB-01 … MB-16'], ['Computer with Chrome or Edge', '1–2', 'Mission Control console and Present screen'], ['Projector or large screen with speakers', '1', 'Videos and Present screen']]))

    C['descargas.html'] = (
     '<p class="intro">All the public workshop material. The instructor’s cheat sheet and the full guide contain the solutions, so they are not published here: ask Club Robótica Granada for them. The printed materials are in Spanish.</p>'
     + '<p><a class="btn" href="%sCodigo-Orbita-publico.zip" download>%s Download everything (.zip)</a></p>' % (DL, icon('descarga', 16))
     + h2('Mission notebooks')
     + '<div class="docprev">' + ''.join('<a href="%s01_Documentos/codigo-orbita-cuadernos-de-mision.pdf" target="_blank" rel="noopener"><img src="img/docs/cuadernos-de-mision-p%d.jpg" alt="Mission notebook, page %d" loading="lazy"></a>' % (DL, i, i) for i in range(1, 5)) + '</div>'
     + '<div class="descargas">' + dl(DL + '01_Documentos/codigo-orbita-cuadernos-de-mision.pdf', 'Mission notebooks (Spanish)', '4 pages per team (1 to 6), A4 double-sided') + '</div>'
     + h2('Infographics') + '<div class="galeria">' + fig('img/docs/codigo-orbita-infografia.jpg', 'Workshop infographic', 'Presentation infographic (Spanish).') + fig('img/docs/codigo-orbita-ficha-tecnica.jpg', 'Technical sheet', 'Technical sheet: wiring, pins, radio, numbering and routes (Spanish).') + '</div>'
     + h2('Videos') + '<div class="descargas">' + dl(DLV + 'code-orbit-transmission.mp4', 'Opening video: the transmission (English)', '1 min · 1280×720') + dl(DLV + 'code-orbit-mission-accomplished.mp4', 'Closing video: mission accomplished (English)', '46 s · 1280×720')
     + dl(DL + '06_Videos/codigo-orbita-transmision.mp4', 'Opening video (Spanish)', '1 min · 1280×720') + dl(DL + '06_Videos/codigo-orbita-mision-cumplida.mp4', 'Closing video (Spanish)', '49 s · 1280×720') + '</div>'
     + h2('Console') + '<div class="descargas">' + dl(DL + '03_Simulador/codigo-orbita-simulador.html', 'Mission Control console (Spanish)', 'Works without Internet · Chrome or Edge') + '</div>'
     + h2('micro:bit programs') + '<div class="descargas">' + ''.join(dl('%s04_Programas_microbit/baliza-%s.hex' % (DL, n), 'Beacon %s' % n.upper(), BALIZAS[k]['mb']) for k, n in zip(CIRCUITO, ('alfa', 'beta', 'gamma', 'delta', 'epsilon', 'zeta')))
     + dl(DL + '04_Programas_microbit/omega.hex', 'OMEGA station', 'MB-07 and MB-08') + ''.join(dl('%s04_Programas_microbit/brujula-equipo%d.hex' % (DL, q), 'Compass team %d' % q, mb_brujula(q)) for q in range(1, 7))
     + dl(DL + '04_Programas_microbit/base.hex', 'USB base', 'MB-16 (optional)') + ''.join(dl('%s04_Programas_microbit/codigo_fuente/%s' % (DL, f), 'Source code: ' + f, 'MakeCode JavaScript') for f in ('brujula.ts', 'base.ts')) + '</div>'
     + h2('3D printing') + P('STL and OpenSCAD files are in <a href="impresion-3d.html">3D printing</a>, next to each part.'))
    return C


def portada_en(G):
    globals().update(G)
    cards = ''.join('<a class="card" href="%s"><span class="card-ico">%s</span><span class="card-tag">%s</span><span class="card-t">%s</span><span class="card-d">%s</span></a>' % (
        f, icon(ic, 24), n, e(t), e(d)) for f, n, t, ic, d in SECCIONES_EN)
    return ('<section class="hero"><div><p class="kicker">%s · ESERO Spain · ESA</p><h1>Code <em>Orbit</em></h1>'
            '<p class="tagline">&gt; iss.status = "OUT OF ORBIT"</p>'
            '<p class="lead">A solar storm has just hit the <b>International Space Station</b>. Its orbit program has been wiped out and, 400 km above our heads, the station is losing altitude.</p>'
            '<p class="lead">Before losing power, the crew sent seven fragments of the rescue code down to Earth. Six are waiting in radio beacons hidden around the <b>Parque de las Ciencias de Granada</b>; the seventh is still stuck behind a broken antenna. '
            'Only the rescue teams, guided by a micro:bit radio compass, can collect them and bring the ISS back to orbit.</p>'
            '<p class="creditos">A mission created by <b>Club Robótica Granada</b> for <b>ESERO Spain</b></p>'
            '<a class="btn" href="mision.html">%s Start the mission</a><a class="btn btn2" href="presentar.html">▶ Present (Live)</a><a class="btn btn2" href="%s" target="_blank" rel="noopener">%s Open the console</a>'
            '<div class="stats"><span><b>30–40</b>minutes</span><span><b>6</b>radio beacons</span><span><b>≤ %d</b>teams</span><span><b>16</b>micro:bit</span></div></div>'
            '<div class="hero-art">%s</div></section>'
            '<section class="panel home-sec"><h2>Contents</h2><p>Everything you need to run the workshop again: the story, how each part works, the programs, the 3D parts and the documents. The workshop materials themselves are in Spanish.</p>'
            '<div class="cards">%s</div></section>'
            '<section class="panel home-sec"><h2>How to use this site</h2><div class="tres">'
            '<div>%s<h3>To understand the workshop</h3><p>Start with “The mission” and “How it works”: in ten minutes you have the full picture.</p></div>'
            '<div>%s<h3>To build it</h3><p>Beacons, compass, OMEGA, programs and 3D printing explain each part with its wiring and files.</p></div>'
            '<div>%s<h3>On the day</h3><p>“Running the session” and the “Present” screen are what you need in the Open Lab.</p></div></div></section>'
            ) % (CLUB, icon('cohete', 16), SIM, icon('externo', 16), MAX_EQUIPOS, svg.ventana(), cards, icon('historia', 26), icon('cubo', 26), icon('equipo', 26))

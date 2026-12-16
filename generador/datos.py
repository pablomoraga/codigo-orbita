# -*- coding: utf-8 -*-
# Fuente única de datos del taller «Código Órbita». Todos los documentos salen de aquí.

TITULO = "CÓDIGO ÓRBITA"
ORG = "Club Robótica Granada · ESERO Spain · ESA · Parque de las Ciencias de Granada"
DURACION = "30–40 min"
MAX_EQUIPOS = 6

# Balizas: letra, nombre, griego, lugar (para el adulto), orden, número, paso en el manual, MB
BALIZAS = {
 "A": dict(nombre="ALFA", griego="α", lugar="Sala Explora (en la entrada, fuera de la sala)",
           lugar_corto="Sala Explora", orden="IMPULSO", numero="3", paso=3, mb="MB-01",
           transmision="«Enviamos este fragmento al rincón de los exploradores más jóvenes del museo. "
                       "Allí se aprende tocando y probando… igual que aprendemos nosotros aquí arriba.»",
           pista="Una sala para los científicos más pequeños, de 3 a 10 años: allí se mueve una locomotora, "
                 "se construye una ciudad y se juega con imanes y balanzas. Su nombre es justo lo que estáis "
                 "haciendo ahora mismo.",
           dato="En la EEI se hacen cientos de experimentos que en la Tierra serían imposibles, porque allí "
                "todo flota."),
 "B": dict(nombre="BETA", griego="β", lugar="EXPLORA el Desván del Museo (en la entrada)",
           lugar_corto="Desván del Museo", orden="VELOCIDAD", numero="28", paso=5, mb="MB-02",
           transmision="«Este fragmento está escondido entre objetos antiguos. Hace poco más de un siglo, "
                       "la radio era un invento nuevo… y hoy nos permite hablar con vosotros desde el espacio.»",
           pista="En las casas antiguas, lo que ya no se usa se guarda arriba del todo, bajo el tejado. "
                 "El museo también tiene ese lugar, lleno de objetos raros para adivinar qué son y para qué servían.",
           dato="Las ondas de radio viajan a la velocidad de la luz: 300 000 kilómetros en un solo segundo."),
 "G": dict(nombre="GAMMA", griego="γ", lugar="Pabellón Viaje al Cuerpo Humano",
           lugar_corto="Viaje al Cuerpo Humano", orden="ORIENTAR", numero="90", paso=2, mb="MB-03",
           transmision="«Este fragmento está donde se estudia el cuerpo humano. Aquí arriba, sin gravedad, "
                       "nuestros músculos y huesos se debilitan, así que lo vigilamos cada día.»",
           pista="Un viaje sin salir del museo: empieza en una célula, pasa por la piel, el corazón y los pulmones, "
                 "y termina en el cerebro. Por el camino hay un esqueleto de ballena y corazones de animales.",
           dato="Para mantenerse fuertes, los astronautas de la EEI hacen unas 2 horas de ejercicio al día."),
 "D": dict(nombre="DELTA", griego="δ", lugar="Exposición «Titanic. Enseñanzas de la gran tragedia»",
           lugar_corto="Titanic", orden="VUELTAS", numero="16", paso=6, mb="MB-04",
           transmision="«Para este fragmento elegimos un lugar que recuerda lo importante que es pedir "
                       "ayuda por radio a tiempo.»",
           pista="Fue el barco más famoso de su época y se hundió en su primer viaje, en 1912. En el museo hay "
                 "una maqueta suya de 12 metros, más larga que un autobús.",
           dato="La noche del naufragio, el Titanic pidió auxilio por radio y el barco Carpathia acudió a "
                "rescatar a los supervivientes."),
 "E": dict(nombre="ÉPSILON", griego="ε", lugar="Exposición «Tocar el cielo. Explorar el espacio»",
           lugar_corto="Tocar el cielo", orden="ENERGIA", numero="100", paso=1, mb="MB-05",
           transmision="«Este fragmento descansa entre meteoritos y trajes espaciales, junto a quienes "
                       "soñaron, como nosotros, con explorar el espacio.»",
           pista="Meteoritos que cuentan cómo nació el Sistema Solar, trajes de la carrera espacial y el "
                 "telescopio de un ingeniero granadino. Es la exposición del museo dedicada a explorar el "
                 "espacio… ¡como esta misión!",
           dato="Un traje para salir de la estación es como una pequeña nave: da aire y protege del frío, "
                "del calor y de las partículas que viajan por el espacio."),
 "Z": dict(nombre="ZETA", griego="ζ", lugar="Exterior, junto a la Torre de Observación (zona de máquinas)",
           lugar_corto="Torre de Observación", orden="ALTITUD", numero="415", paso=4, mb="MB-06",
           transmision="«Este fragmento está junto a lo más alto del Parque: las antenas se "
                       "colocan arriba para que su señal llegue más lejos.»",
           pista="Una torre de 50 metros desde la que se ven Sierra Nevada y la Vega de Granada. A sus pies hay "
                 "máquinas para jugar a ser ingenieros, como una excavadora. La baliza está junto a las "
                 "máquinas: no hace falta subir.",
           dato="La EEI vuela unas 8 000 veces más alto que lo que mide esta torre."),
}
CIRCUITO = ["A", "B", "G", "D", "E", "Z"]          # sentido del recorrido
def ruta(equipo):                                 # el equipo n empieza en la baliza n
    i = (equipo - 1) % 6
    return CIRCUITO[i:] + CIRCUITO[:i]

OMEGA = dict(orden="ANTENA", numero="5", paso=7, mb=["MB-07", "MB-08"])

# Código final en el orden del manual de vuelo
MANUAL = [
 "Sin energía no funciona nada: primero hay que cargar al máximo los paneles solares.",
 "Antes de acelerar, hay que apuntar la estación hacia su trayectoria.",
 "Con la estación bien apuntada, se encienden los motores.",
 "El empujón de los motores la sube hasta la altura de su órbita.",
 "Ya arriba, hay que ajustar lo rápido que va para no volver a caer.",
 "Se comprueba que la órbita es buena contando las vueltas que dará a la Tierra cada día.",
 "Por último, hay que recuperar la comunicación con la Tierra.",
]
def solucion():
    pasos = sorted(((b["paso"], b["nombre"], b["orden"], b["numero"]) for b in BALIZAS.values()))
    pasos.append((7, "OMEGA", OMEGA["orden"], OMEGA["numero"]))
    return pasos

# OMEGA: bornas
ARRIBA = [("verde", "P1"), ("rojo", "P2"), ("amarillo", "P8"), ("azul", "P9")]
ABAJO  = [("amarillo", "P13"), ("azul", "P14"), ("verde", "P15"), ("rojo", "P16")]
SOL_OMEGA = {"verde": "azul", "rojo": "amarillo", "amarillo": "verde", "azul": "rojo"}
PISTAS_OMEGA = [
 "Ningún cable une dos bornas del mismo color.",
 "El rojo de arriba busca el color del Sol.",
 "El azul de arriba busca el color de Marte.",
]
COLOR_HEX = {"verde": "#1f9d55", "rojo": "#d7263d", "amarillo": "#f2c200", "azul": "#1e6fd9"}

# Numeración de las micro:bit
MICROBITS = [
 ("MB-01 … MB-06", "Balizas ALFA, BETA, GAMMA, DELTA, ÉPSILON y ZETA", "baliza-alfa … baliza-zeta"),
 ("MB-07 y MB-08", "Estaciones OMEGA 1 y 2 (iguales)", "omega"),
 ("MB-09 … MB-14", "Brújulas de los equipos 1 a 6", "brujula-equipo1 … brujula-equipo6"),
 ("MB-15", "Brújula de repuesto", "la del equipo cuya brújula falle"),
 ("MB-16", "Base USB del ordenador de la consola (opcional)", "base"),
]
def mb_brujula(equipo): return "MB-%02d" % (8 + equipo)

RADIO = dict(grupo=117, banda=42, potencia="6 (base 7)", cerca=-60, guardar=-65)

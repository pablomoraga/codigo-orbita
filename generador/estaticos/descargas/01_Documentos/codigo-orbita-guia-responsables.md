# 🛰️ Código Órbita · Guía para responsables del taller

**30–40 min · hasta 6 equipos con un adulto acompañante · Parque de las Ciencias de Granada · Open Lab**
Club Robótica Granada · ESERO Spain · ESA

---

## 1. El taller en una página

Cada equipo, con un adulto, recorre el Parque buscando **6 radiobalizas** con su **brújula de radio** (una micro:bit en una carcasa de mini satélite). En cada baliza pulsa el botón grande y la pantalla le muestra un fragmento del programa: una **orden** y un **número**, que apunta en su **cuaderno de misión**. El séptimo fragmento lo consigue en el Open Lab reparando la antena de la **estación OMEGA** (hay 2 estaciones iguales). Con los 7 fragmentos en el orden del manual de vuelo escribe el programa en la **consola de Control de Misión**, y la Estación Espacial Internacional (EEI) vuelve a su órbita.

| Paso | Baliza | Lugar | Comando |
|---|---|---|---|
| 1 | ÉPSILON | Tocar el cielo | `eei.ENERGIA(100);` |
| 2 | GAMMA | Viaje al Cuerpo Humano | `eei.ORIENTAR(90);` |
| 3 | ALFA | Sala Explora | `eei.IMPULSO(3);` |
| 4 | ZETA | Torre de Observación | `eei.ALTITUD(415);` |
| 5 | BETA | Desván del Museo | `eei.VELOCIDAD(28);` |
| 6 | DELTA | Titanic | `eei.VUELTAS(16);` |
| 7 | OMEGA | Open Lab (estaciones OMEGA 1 y 2) | `eei.ANTENA(5);` |

Las letras de las balizas no siguen el orden del manual a propósito: los equipos tienen que pensar qué fragmento va en cada paso. **Todas las soluciones, rutas y averías están en la «Chuleta del monitor».**

---

## 2. La historia

### 2.1 Qué contar en el briefing (≈ 3 min)

> «La Estación Espacial Internacional es el laboratorio más grande que hemos construido fuera de la Tierra. Vuela a unos 400 kilómetros de altura, a unos 28 000 km/h, y da una vuelta a la Tierra cada hora y media. Dentro viven astronautas de varios países.
>
> Hace unos minutos, una tormenta solar —una nube enorme de partículas lanzada por el Sol— ha borrado el programa que controla su órbita. Sin él, la estación va perdiendo altura.
>
> Antes de quedarse a oscuras, la tripulación partió el programa de rescate en 7 fragmentos y los envió por radio a la Tierra. Seis llegaron a **radiobalizas de emergencia** repartidas por el Parque, como las que llevan los barcos y los aviones para que los encuentren. El séptimo está atrapado aquí, en la estación OMEGA, porque su antena se ha desconectado.
>
> Cada equipo tiene una **brújula** que no señala el norte: es un **receptor de radio**. Cuanto más cerca de una baliza, más luces se encienden. Cuando parpadeen todas, estáis al lado: pulsad su botón y apuntad el fragmento en vuestro cuaderno. Después reparad la antena de OMEGA y enviad el programa desde la consola. La tripulación cuenta con vosotros.»

### 2.2 Las piezas de la historia

| En el taller | En la historia | En la realidad |
|---|---|---|
| Baliza (micro:bit, pantalla y pulsador en una caja) | Radiobaliza de emergencia con un fragmento | Las radiobalizas existen: barcos, aviones y montañeros las llevan para que los localicen |
| Brújula (micro:bit en el mini satélite) | Receptor de radio del equipo de rescate | Mide la intensidad de la señal, como en la «caza del zorro» de los radioaficionados |
| Estación OMEGA (8 bornas y 4 cables) | La antena de la estación terrena | La micro:bit comprueba qué bornas están unidas (prueba de continuidad) |
| Consola (página web) | Control de Misión | Telemetría calculada con datos reales de la órbita de la EEI |

Cada baliza del cuaderno lleva una **transmisión de la tripulación**, una **pista** para encontrar el lugar y un **dato espacial**. Ningún texto depende del orden de la ruta, así que sirve para los 6 recorridos.

---

## 3. Qué entregar a cada equipo

| Material | Notas |
|---|---|
| **Cuaderno de misión** | 4 páginas A4, impresas a doble cara y grapadas (2 hojas). Cada equipo tiene el suyo, con su ruta. **Pág. 1:** informe de situación, brújula y puestos. **Págs. 2–3:** las 6 balizas con casillas para la orden y el número, y sellos. **Pág. 4:** estación OMEGA, manual de vuelo, las 7 líneas del programa y sellos finales |
| **Mapa del Parque** | El oficial del museo, con los 6 lugares marcados (sin numerar: el orden lo da el cuaderno) |
| **Bolígrafo** | Uno por equipo |
| **Brújula** | La de su número: equipo 1 = MB-09 … equipo 6 = MB-14. Entregadla encendida: muestra `EQ1`, `EQ2`… |

**Puestos a bordo** (se turnan en cada baliza): **Radar** lleva la brújula · **Comandante** anota · **Ingeniería** conecta los cables de OMEGA · **Comunicaciones** escribe en la consola.

**Adulto acompañante:** mantiene al grupo junto y a buen ritmo y cuida las normas del museo. Bajo cada pista tiene, en letra pequeña, el lugar exacto por si se atascan. La brújula y el cuaderno los llevan los niños.

---

## 4. Cronograma y rutas

| Minutos | Dónde | Qué pasa |
|---|---|---|
| 0–4 | Open Lab | Alarma en la consola, historia, puestos y entrega de kits |
| 4–26 | Parque | 6 balizas, unos 3–4 min cada una contando el camino |
| 26–31 | Open Lab | Estación OMEGA (2 estaciones) |
| 31–38 | Open Lab | Consola: programa, la EEI vuelve a su órbita, mensaje y certificado |
| 38–40 | Open Lab | Sellos, insignia y devolución de la brújula |

Con 6 balizas repartidas por el Parque, el tiempo es ajustado. **Salidas escalonadas de 1–2 min** evitan colas en OMEGA y en la consola. A los 25 min, el monitor de ruta envía al Open Lab a los equipos retrasados y les dicta los fragmentos que falten.

**Circuito:** Explora (ALFA) → Desván (BETA) → Cuerpo Humano (GAMMA) → Titanic (DELTA) → Tocar el cielo (ÉPSILON) → Torre (ZETA) → Explora. Cada equipo empieza en una baliza distinta y sigue el mismo sentido:

| Equipo | Brújula | Recorrido |
|---|---|---|
| 1 | MB-09 | ALFA → BETA → GAMMA → DELTA → ÉPSILON → ZETA |
| 2 | MB-10 | BETA → GAMMA → DELTA → ÉPSILON → ZETA → ALFA |
| 3 | MB-11 | GAMMA → DELTA → ÉPSILON → ZETA → ALFA → BETA |
| 4 | MB-12 | DELTA → ÉPSILON → ZETA → ALFA → BETA → GAMMA |
| 5 | MB-13 | ÉPSILON → ZETA → ALFA → BETA → GAMMA → DELTA |
| 6 | MB-14 | ZETA → ALFA → BETA → GAMMA → DELTA → ÉPSILON |

Con menos equipos se usan los cuadernos 1, 2, 3… Lo normal es que no participen 6 a la vez.

---

## 5. Las balizas en el Parque

| Lugar | Cuidado con |
|---|---|
| **Sala Explora** | Es para niños de 3 a 10 años, con sesiones guiadas. **La baliza va en la entrada**, fuera de la sala |
| **EXPLORA el Desván del Museo** | Tiene franjas horarias. Mejor también en la entrada |
| **Viaje al Cuerpo Humano** | — |
| **Titanic** | — |
| **Tocar el cielo** | Exposición temporal: comprobad que sigue abierta y en qué planta va la baliza |
| **Torre de Observación** | Fuera, junto a las máquinas; no hace falta subir. Es la única exterior: si llueve, el monitor da el fragmento en la puerta |

- Acordad los puntos exactos con el personal del museo y apuntadlos en la chuleta.
- Balizas entre 0,8 y 1,3 m de altura, sin bloquear el paso ni tocar módulos o vitrinas.
- Separadas al menos 12–15 m, o con una pared en medio, para que las brújulas no se confundan.

**Monitores** (mínimo 3): **M1** en el Open Lab (briefing, consola y cierre) · **M2 y M3** en la ruta, repartidos entre las balizas · **M4** en las estaciones OMEGA (recomendable).

---

## 6. Material técnico

### 6.1 Las 16 micro:bit V2

| N.º | Función | Programa (`.hex`) |
|---|---|---|
| MB-01 … MB-06 | Balizas ALFA, BETA, GAMMA, DELTA, ÉPSILON y ZETA | `baliza-alfa … baliza-zeta` |
| MB-07 y MB-08 | Estaciones OMEGA 1 y 2 (iguales) | `omega` |
| MB-09 … MB-14 | Brújulas de los equipos 1 a 6 | `brujula-equipo1 … brujula-equipo6` |
| MB-15 | Brújula de repuesto | la del equipo cuya brújula falle |
| MB-16 | Base USB del ordenador de la consola (opcional) | `base` |

Para cargar un programa: conecta la micro:bit por USB **con el shield sin alimentación** y arrastra el `.hex` a la unidad **MICROBIT**. Las dos estaciones OMEGA llevan el mismo `omega.hex`. El código fuente está en `04_Programas_microbit/codigo_fuente` (MakeCode, JavaScript).

### 6.2 Baliza (caja IKEA GLIS)

- **Electrónica:** micro:bit V2 en shield Keyestudio, pantalla LCD 1602 I2C (HW-61), pulsador arcade y batería USB.
- **Pantalla** → conector **IIC** del shield: `20`→SDA, `19`→SCL, `V2`→VCC, `G`→GND. **Puente V2 en 5V.**
- **Pulsador arcade** → pin **1** del shield: **COM** a `S` y **NO** a `G`. NC no se usa.
- **Comportamiento:** en reposo la pantalla está apagada y la baliza emite su «latido» por radio cada segundo. Al pulsar aparece `BALIZA ALFA / Fragmento:` y después el comando durante 20 s en dos líneas fijas (`ORDEN: IMPULSO` / `NUMERO: 3`). También lo envía por radio a las brújulas pegadas a ella.
- **Batería USB:** con modo de baja corriente, o se apagará sola. Probadla 30 min antes.
- **Piezas impresas** (`05_Impresion3D/balizas`): una bandeja por baliza con el marco de la LCD (92 × 52 mm, hueco de 72,4 × 25,4 mm, agujeros a 75 × 31 mm, tornillos M3 de cabeza redonda), el marco de la ranura del shield (corte en la tapa de 61,3 × 13,8 mm), el anillo del pulsador y la placa identificativa.

### 6.3 Brújula (mini satélite)

- **Carcasa** (`05_Impresion3D/brujula_satelite`): cuerpo + tapa, 4 tornillos M3 × 10. La tapa es igual para todos los equipos (logo del Club Robótica Granada y «CÓDIGO ÓRBITA»).
- **Montaje:** la micro:bit entra **a presión** en el marco del frontal, sujeta por 6 nervios laterales. Los botones A y B asoman 0,8 mm por sus huecos (A cuadrado, B redondo) y se pulsan directamente. El portapilas va en la cuna de la tapa, y la tapa tiene una llave: solo cierra con la antena hacia arriba.
- **Uso:** al encenderla muestra `EQn`. Un nivel de luces sube al acercarse a una baliza; a ~1 m parpadean los 25 LED. **B** repasa los fragmentos guardados (complemento; se borran al apagar). **A+B** muestra el número de equipo. **Tocar el logo** muestra la letra de la baliza y la señal, para calibrar.
- **Antes de imprimir el cuerpo**, imprimid `satelite_prueba.stl` y comprobad el ajuste con vuestra micro:bit (parámetro `RIB_I` si entra muy dura o queda floja).

### 6.4 Estación OMEGA · reto de la antena (×2)

- **Caja:** caja estanca de 140 × 105 mm con dos tapas impresas (`05_Impresion3D/omega`): arriba, la consola de **8 bornas** (2 filas de 4, agujeros de 7,5 mm); abajo, el marco de la **LCD** con «esero». Las tapas sirven de plantilla para taladrar.
- **Dentro:** micro:bit V2 en shield Keyestudio, LCD en el conector IIC (puente V2 en 5V), alimentación por batería USB o jack del shield.
- **Bornas:** cada una lleva **un solo cable** (terminal de soldar bajo la tuerca → cable → Dupont hembra) a la patita **S** de su pin. **Nunca a V ni a G.**

| Borna de arriba | Pin | Solución | Pin |
|---|---|---|---|
| verde (arriba) | P1 | → azul (abajo) | P14 |
| rojo (arriba) | P2 | → amarillo (abajo) | P13 |
| amarillo (arriba) | P8 | → verde (abajo) | P15 |
| azul (arriba) | P9 | → rojo (abajo) | P16 |

- **Fila de abajo** (de izquierda a derecha): amarillo · azul · verde · rojo.
- **Cómo funciona:** la micro:bit pone a 0 cada pin por turnos y mira qué otros pines bajan a 0 (los demás «escuchan» con su resistencia interna a 1). Así sabe qué borna está unida con cuál. Ningún pin se pone a 1: no hay cortocircuito posible, conecten lo que conecten.
- **El reto:** los niños reciben **4 cables** y el protocolo del cuaderno: *(1) Ningún cable une dos bornas del mismo color · (2) El rojo de arriba busca el color del Sol · (3) El azul de arriba busca el color de Marte.* Con las tres pistas hay una sola solución. La pantalla actúa de marcador: `CANALES OK: 2/4` (con pitido) hasta acertar; con 4/4 muestra `ORDEN: ANTENA` / `NUMERO: 5` y suena la melodía. OMEGA no usa la radio: solo comprueba las conexiones, y el equipo apunta el fragmento en su cuaderno.
- **Entre equipos:** quitar los 4 cables. La pantalla vuelve a `ANTENA OMEGA / Poned 4 cables`.

### 6.5 Radio

| Grupo | Banda | Potencia | Brújula: «aquí» | Brújula: guardar |
|---|---|---|---|---|
| 117 | 42 | 6 (base 7) | señal > -60 | señal > -65 |

Mensajes: `B:<letra>` (latido) · `C:<letra>:<orden>:<número>` (fragmento) · `OK:<equipo>` y `M:<equipo>:<texto>` (de la base al terminar: **solo los muestra la brújula de ese equipo**).

**Calibración en el museo, con gente:** a 1 m de cada baliza, tocad el logo de la brújula. Si sale menos de −60, recompilad las brújulas con `UMBRAL_CERCA` y `UMBRAL_GUARDAR` más bajos.

---

## 7. Consola de Control de Misión

- **Archivo:** `03_Simulador/codigo-orbita-simulador.html`. Funciona sin Internet. Chrome o Edge a pantalla completa, en 1 o 2 ordenadores del Open Lab.
- **Flujo:** nombre del equipo + **número de equipo (1–6)** → 7 líneas `eei.ORDEN(número);` → «Compilar y transmitir» → la EEI vuelve a su órbita → mensaje → certificado.
- **Errores:** cada línea dice qué falla. Desde el 2.º intento aparece «Pedir ayuda a Control». Acepta minúsculas y tildes.
- **Panel del monitor:** `Ctrl + Mayús + M` o triple clic en «ESA»: nueva misión, sonido, demo, conectar la base (MB-16, opcional) y ver la solución. «Probar con las 6 brújulas» comprueba la radio.

---

## 8. Lista de comprobación y plan B

**Día anterior:** programas cargados y micro:bit etiquetadas (MB-01 a MB-16) · baterías cargadas y pilas de repuesto · calibración de radio en el museo · puntos acordados con el personal · cuadernos impresos a doble cara y grapados · mapas marcados · chuleta impresa para cada monitor · consola probada.

**30 min antes:** balizas colocadas (pulsar cada una y comprobar la pantalla) · 6 brújulas encendidas (`EQ1`…`EQ6`) · OMEGA sin cables · consola en «Nueva misión» · kits, sellos e insignias.

| Problema | Solución |
|---|---|
| Falla una brújula | MB-15 con el programa de ese equipo; los fragmentos siguen en el cuaderno |
| Falla una baliza | El monitor dicta la orden y el número (chuleta) |
| OMEGA no responde | El monitor da `ANTENA 5` tras comprobar que el equipo ha resuelto las pistas |
| Falla la consola | Validar el cuaderno con la solución de la chuleta y dar el certificado |

---

**Archivos:** `01_Documentos` (guía, chuleta del monitor, cuadernos de misión) · `02_Infografias` (ficha técnica e infografía) · `03_Simulador` · `04_Programas_microbit` (`.hex` y código fuente) · `05_Impresion3D` (balizas, brújula, OMEGA, insignia).

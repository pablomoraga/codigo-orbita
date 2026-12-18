# Contexto del proyecto «Código Órbita» (para retomarlo en otro chat)

Si abres un chat nuevo con Claude para modificar algo, empieza con:
> «Clona github.com/pablomoraga/codigo-orbita y lee CONTEXTO.md antes de tocar nada.»

## Qué es
Taller del **Club Robótica Granada** para ESERO Spain (ESA) en el Parque de las Ciencias de Granada (Open Lab).
30–40 min, hasta 6 equipos de niños de 7 a 13 años con un adulto. La EEI ha perdido la órbita: cada equipo busca
6 radiobalizas con una brújula micro:bit, resuelve la estación OMEGA (cables) y escribe el programa en la consola web.

## Datos clave (fuente única: `generador/datos.py`, igual que `fuentes/documentos/datos.py`)
- Programa correcto: `ENERGIA(100) ORIENTAR(90) IMPULSO(3) ALTITUD(415) VELOCIDAD(28) VUELTAS(16) ANTENA(5)`.
- Balizas: ALFA Sala Explora IMPULSO 3 (MB-01) · BETA Desván VELOCIDAD 28 (MB-02) · GAMMA Cuerpo Humano ORIENTAR 90 (MB-03)
  · DELTA Titanic VUELTAS 16 (MB-04) · ÉPSILON Tocar el cielo ENERGIA 100 (MB-05) · ZETA Torre de Observación ALTITUD 415 (MB-06).
- Circuito ALFA→BETA→GAMMA→DELTA→ÉPSILON→ZETA; el equipo n empieza en la baliza n.
- Numeración: OMEGA MB-07/08 · brújulas equipo 1–6 = MB-09…MB-14 · repuesto MB-15 · base USB MB-16.
- Radio: grupo 117, banda 42, potencia 6 (base 7). Brújula: CERCA −60, GUARDAR −65.
  Mensajes: `B:<letra>`, `C:<letra>:<orden>:<num>`, `OK:<equipo>`, `M:<equipo>:<texto>`.
- OMEGA (sin radio): arriba verde P1, rojo P2, amarillo P8, azul P9; abajo amarillo P13, azul P14, verde P15, rojo P16.
  Solución: verde→azul, rojo→amarillo, amarillo→verde, azul→rojo. Pistas: sin colores iguales; rojo busca el color del Sol;
  azul busca el color de Marte. Una sola solución (comprobadas las 24 combinaciones). Escaneo: un pin a 0, el resto con pull-up; nunca a 1.
- Baliza: LCD 1602 I2C (dirección 39, alternativa 63) al conector IIC con puente V2 en 5V; arcade al pin 1 (COM→S, NO→G).

## Dónde está cada cosa
| Carpeta | Contenido |
|---|---|
| `generador/` | Web (build.py, svg.py, estilo.css, app.js, datos.py). `python generador/build.py` → `_salida/web` |
| `generador/estaticos/descargas/` | Material final: PDF, .hex, consola, STL/SCAD y el .zip completo |
| `fuentes/documentos/` | Generadores de los PDF: `cuaderno.py`, `chuleta.py`, `guia.py` (HTML → PDF con Playwright, `topdf.js`) |
| `fuentes/simulador/` | `sim_template.html` + `mask.b64`: la consola se genera sustituyendo `__MASK__` por el contenido de `mask.b64` |
| `fuentes/programas/` | Código MakeCode (`baliza.ts`, `brujula.ts`, `omega.ts`, `base.ts`) y `build.py` (compilación local con pxt) |
| `fuentes/infografias/` | HTML de la infografía y la ficha técnica (se pasan a JPG con captura de pantalla) |
| `fuentes/videos/` | Vídeos de inicio y cierre en español e inglés (`?lang=en`): páginas animadas (`inicio.html`, `final.html`) filmadas con Playwright (`render.js`), mezcla de sonido y voz (`mezcla.py`, `plan.json` con los tiempos) y el generador de voces de Windows (`GENERAR-VOCES.bat`) |
| `fuentes/impresion3d/` | SCAD editables: satélite (+ logo_crg), bandejas de balizas, tapas OMEGA, insignia |

Notas:
- Los scripts de `fuentes/` tienen rutas del espacio de trabajo original (`/home/claude/...`): hay que ajustarlas.
- Lo más sencillo para cambiar un programa: pegar el `.ts` en makecode.microbit.org (JavaScript), añadir la extensión
  de la LCD I2C 1602 en las balizas/OMEGA, y descargar el .hex. Baliza: cambiar las 4 primeras líneas. Brújula: `EQUIPO`.
- Si cambias un dato del taller, cámbialo en `datos.py` y regenera web y PDF; revisa también consola, ficha y programas.

## Publicación
- Web: https://pablomoraga.github.io/codigo-orbita/ (GitHub Actions publica cada cambio en `main`).
- Consola online: https://pablomoraga.github.io/codigo-orbita/simulador/
- Enlazada desde la pestaña «Talleres» de https://pablomoraga.github.io/
- Colaborador invitado: jajulca.

## Presentar (Live)
`presentar.html`: diapositivas a pantalla completa para proyectar a los participantes, sin soluciones (flechas o espacio para avanzar, F para pantalla completa). Incluye los dos vídeos.

## Soluciones fuera de la web
La web pública no muestra soluciones: se quitaron la página de soluciones, la chuleta, la guía completa y el código de balizas/OMEGA de las descargas.
Esos archivos están en el paquete privado del Club (no en `generador/estaticos/descargas`). OJO: este repositorio es público y `datos.py` y `fuentes/` sí contienen las soluciones.

## Versión en inglés
`generador/contenido_en.py` (textos, tablas de traducción de la plantilla y de Presentar). Se publica en `/en/`. Los diagramas usan `svg.LANG`.

## Sin conexión (PWA)
`build.py` genera `manifest.webmanifest` y `sw.js`. En Presentar, el botón «Sin conexión» guarda los vídeos en caché.

## Pendiente
- Voces actuales: español con Microsoft Edge TTS «es-ES-XimenaNeural» (acento de España, `fuentes/videos/voces_edge.py`); inglés con Kokoro TTS bf_emma (`fuentes/videos/voces_kokoro.py`).
- Probar OMEGA físicamente con los cables de la solución.
- Calibrar la radio en el museo (a 1 m de cada baliza, tocar el logo de la brújula).
- Decidir si la licencia de esta web (CC BY-NC 4.0) debe igualarse a la de la web principal (CC BY-NC-ND 4.0).

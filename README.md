# 🛰️ Código Órbita

**Taller del [Club Robótica Granada](https://pablomoraga.github.io/)** para ESERO Spain (ESA) y el Parque de las Ciencias de Granada (Open Lab).

Equipos de familias (niños de 7 a 13 años con un adulto) recorren el Parque con una **brújula de radio** hecha con micro:bit, encuentran **6 radiobalizas**, reparan la antena de la **estación OMEGA** y escriben en la **consola de Control de Misión** el programa que devuelve la Estación Espacial Internacional a su órbita. 30–40 minutos, hasta 6 equipos.

🌐 **Web del taller:** https://pablomoraga.github.io/codigo-orbita/
▶️ **Presentar (Live) para proyectar:** https://pablomoraga.github.io/codigo-orbita/presentar.html
🖥️ **Consola de Control de Misión:** https://pablomoraga.github.io/codigo-orbita/simulador/

## Qué hay en la web

| | Apartado |
|---|---|
| 01 | La misión: historia y briefing |
| 02 | Cómo funciona: fases, circuito por el Parque y cronograma |
| 03 | Las balizas: dónde están, qué muestran y conexiones |
| 04 | La brújula: radar de radio y carcasa de mini satélite |
| 05 | Estación OMEGA: el reto de los cables y cómo los detecta la micro:bit |
| 06 | Consola de Control de Misión |
| 07 | Programas micro:bit (`.hex` y código fuente) y radio |
| 08 | Impresión 3D (STL y OpenSCAD) |
| 09 | Organizar la sesión: material, puestos, monitores y plan B |
| 10 | Material y compra |
| 11 | Descargas (también el paquete público en `.zip`) |
| ▶ | Presentar (Live): pantallas para proyectar, con cronómetro y vídeos; funciona sin conexión |

🇬🇧 **English version:** https://pablomoraga.github.io/codigo-orbita/en/

## Cómo se genera

La web es estática y se genera con Python (sin dependencias):

```
python generador/build.py      # crea _salida/web
```

Cada vez que se sube un cambio a `main`, la acción **Construir y publicar la web** la genera y la publica en GitHub Pages. Más detalles en [GUIA-EDICION.md](GUIA-EDICION.md).

## Licencia

© Pablo Moraga · Club Robótica Granada. Material educativo con licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es).
micro:bit es una marca de la Micro:bit Educational Foundation. ESA, ESERO e IKEA son marcas de sus propietarios.

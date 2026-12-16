# Guía de edición

## Estructura

```
generador/
  build.py        contenido de todas las páginas y plantilla
  datos.py        datos del taller: balizas, rutas, solución, OMEGA, numeración (fuente única)
  svg.py          ilustraciones y diagramas propios (EEI, ventana, circuito, bornas, radar…)
  estilo.css      estilo (espacio, atmósfera azul y paneles lunares)
  app.js          menú en móvil y soluciones difuminadas
  arte/fondo.py   genera el fondo (la Tierra vista desde la EEI): estaticos/img/fondo.jpg
  estaticos/
    img/          fotos, renders de las piezas, capturas de la consola y vistas de los PDF
    descargas/    material del taller (misma estructura que el .zip)
.github/workflows/pages.yml   publica la web en GitHub Pages
```

## Cambiar algo

- **Un texto:** búscalo en `generador/build.py` (cada página empieza con un comentario `# ==== 0X · NOMBRE`).
- **Un dato del taller** (lugar de una baliza, una ruta, la solución): cámbialo en `generador/datos.py` y se actualiza en todas las páginas.
- **Un archivo para descargar:** sustitúyelo en `generador/estaticos/descargas/` con el mismo nombre. La consola de `simulador/` se copia de `descargas/03_Simulador/`.
- **Probar en local:** `python generador/build.py` y abre `_salida/web/index.html`.

## Publicación

En el repositorio: **Settings → Pages → Source: GitHub Actions** (solo una vez). Después, cada cambio en `main` se publica solo en unos 2 minutos.

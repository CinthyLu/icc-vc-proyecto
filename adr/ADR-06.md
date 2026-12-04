# ADR-06 · B2 · Segmentación clásica y recorte

**Responsable:** Cinthya Ramón
**Estado:** aceptada

## Contexto

Con 512 px y el canal b\* (ADR-03 y ADR-04), Otsu deja puntos sueltos en el fondo y huecos dentro de la fruta por los reflejos: en la foto de manzana de ejemplo salen 209 regiones. Hay que limpiar la máscara, separar regiones y recortar cada una.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Otsu + apertura y cierre 3×3 | Rechazada | Deja más puntos sueltos; Dice 0,643 |
| Otsu + apertura y cierre 5×5 | Rechazada | Dice 0,649, dentro del margen, pero más errores de conteo que 7×7 |
| Otsu + apertura y cierre 7×7 | Aprobada | Mayor Dice (0,656) y menor error de conteo (1,3) |
| Componentes conectados | Aprobada | Mismo Dice que watershed, la mitad del tiempo y 3 veces menos error de conteo |
| Distancia + watershed | Rechazada | No cambia los píxeles de fruta (mismo Dice) y parte una fruta en varias: el error de conteo sube de 1,3 a 4,5 |
| Canny 50/150 rellenado | Rechazada | Dice 0,425: los bordes de cajas, rejillas y etiquetas se rellenan como si fueran fruta |
| Canny 100/200 rellenado | Rechazada | Dice 0,368: con umbrales más altos los contornos de la fruta quedan abiertos y no se rellenan |

## Evidencia

`notebooks/b2_segmentacion.ipynb` · `resultados/b2_segmentacion.csv` · `figuras/b2/01_pasos.png` · `figuras/b2/02_recortes.png` · `figuras/b2/03_fallos.png`

18 fotos con máscara. Error de conteo = |regiones detectadas − regiones anotadas|.

| Máscara inicial | Kernel | Separación | Dice | IoU | Error de conteo |
|---|---:|---|---:|---:|---:|
| Otsu | 7×7 | componentes | **0,656** | 0,520 | **1,3** |
| Otsu | 7×7 | watershed | 0,656 | 0,520 | 4,5 |
| Otsu | 5×5 | componentes | 0,649 | 0,512 | 1,5 |
| Otsu | 3×3 | componentes | 0,643 | 0,504 | 1,6 |
| Canny 50/150 | 5×5 | componentes | 0,425 | 0,289 | 1,7 |
| Canny 100/200 | 5×5 | componentes | 0,368 | 0,255 | 1,9 |

Por fruta, con la opción aprobada: banano 0,74, manzana 0,70 y mango 0,55.

## Decisión

Otsu sobre b\* → apertura y cierre con elipse 7×7 → componentes conectados → recorte con `boundingRect` de cada región mayor al 1 % de la imagen. La apertura (erosión y luego dilatación) borra los puntos sueltos; el cierre (dilatación y luego erosión) tapa los huecos de los reflejos. El elemento es elíptico porque la fruta es redondeada.

## Consecuencias

- La región corresponde a un grupo de fruta (caja o racimo), no a cada fruta individual: las frutas de percha están en contacto.
- El mango no llega a la meta de 0,7 (0,55): cuando el fondo es madera o letreros amarillos, b\* no lo separa de la fruta.
- Las máscaras de banano usan dos criterios (racimo entero o cada banano); unificarlas en "racimo" haría el Dice comparable.

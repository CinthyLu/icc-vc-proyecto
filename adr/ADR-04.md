# ADR-04 · B1 · Espacio de color

**Responsable:** Fernando Sánchez
**Estado:** aceptada

## Contexto

En gris, Otsu confunde la fruta con la madera y las etiquetas de la percha (Dice 0,41). Hay que elegir el canal en el que la fruta y el fondo tengan valores más distintos.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Gris | Rechazada | La fruta y la madera tienen el mismo brillo |
| H (HSV) | Rechazada | El rojo y el amarillo están juntos al inicio del círculo de tono y el fondo también cae ahí |
| S (HSV) | Rechazada | Separa bien la fruta del piso gris, pero no de la madera ni de los empaques de colores |
| a\* (Lab) | Rechazada | Eje verde-rojo: solo la manzana roja se aleja del fondo |
| b\* (Lab) | Aprobada | Eje azul-amarillo: mango, banano y manzana son amarillos o rojizos y el fondo es neutro o azul |

## Evidencia

`notebooks/b1_preprocesamiento.ipynb` · `resultados/b1_color.csv` · `figuras/b1/02_canales.png` · `figuras/b1/03_otsu.png` · `figuras/b1/04_histogramas.png`

18 fotos con máscara, a 512 px. Solape = parte común de los histogramas de fruta y fondo (0 = separados por completo).

| Canal | Dice | Solape |
|---|---:|---:|
| Gris | 0,406 | 0,65 |
| H | 0,181 | 0,52 |
| S | 0,551 | 0,44 |
| a\* | 0,426 | 0,70 |
| **b\*** | **0,637** | **0,33** |

## Decisión

Canal **b\*** de Lab: mayor Dice (0,086 sobre S, mucho más que el margen de 0,02) y menor solape.

## Consecuencias

- `CANAL = 'b'` en `src/utils.py`.
- b\* no depende del brillo (eso va en L\*), así que las fotos oscuras afectan poco a la segmentación. Se comprueba en ADR-05.

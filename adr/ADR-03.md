# ADR-03 · B1 · Tamaño de trabajo

**Responsable:** Fernando Sánchez
**Estado:** aceptada

## Contexto

Las fotos tienen 12 MP (hasta 4080×3060). Procesarlas a ese tamaño es lento y no mejora la segmentación. Hay que elegir un lado mayor que mantenga el Dice y deje la fruta con suficiente detalle para el recorte.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| 256 px | Rechazada | Mismo Dice, pero la fruta queda de 20 px de diámetro y el recorte pierde la forma |
| 512 px | Aprobada | Mismo Dice que 768, la fruta conserva 39 px de diámetro y procesa 2,25 veces menos píxeles que 768 |
| 768 px | Rechazada | No mejora el Dice y cuesta más en cada paso posterior |

## Evidencia

`notebooks/b1_preprocesamiento.ipynb` · `resultados/b1_tamano.csv` · `figuras/b1/01_tamano.png`

18 fotos con máscara (banano 7, mango 7, manzana 4), Otsu en gris.

| Lado | Dice | Diámetro de la fruta (mediana) |
|---|---:|---:|
| 256 | 0,409 | 20 px |
| 512 | 0,406 | 39 px |
| 768 | 0,402 | 58 px |

## Decisión

Lado mayor de **512 px**, con `INTER_AREA` en la imagen (promedia los píxeles y evita el aliasing) e `INTER_NEAREST` en la máscara (conserva los valores 0 y 255).

## Consecuencias

- Todas las fases leen las fotos con `leer(ruta, 512)`.
- El Dice en gris es bajo (0,41): el tamaño no es el problema, sino el canal. Se resuelve en ADR-04.

# ADR-05 · B1 · Corrección de luz y filtro de ruido

**Responsable:** Fernando Sánchez
**Estado:** aceptada

## Contexto

A1 encontró 31 fotos oscuras (V < 100), ruido bajo (σ ≤ 4,5) y nada de sal y pimienta. Hay que decidir si corregir la luz en las fotos oscuras y si filtrar el ruido antes de segmentar sobre b\*.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Luz: ninguna | Aprobada | Mayor Dice; b\* separa el color del brillo, así que aclarar la foto no cambia la fruta en ese canal |
| Luz: gamma 0,7 | Rechazada | Baja el Dice 0,013 |
| Luz: ecualización global | Rechazada | Baja el Dice y es la que más altera la imagen (SSIM 0,955) |
| Luz: CLAHE (2,0; 8×8) | Rechazada | Baja el Dice 0,019: al ecualizar por zonas realza también el fondo |
| Ruido: ninguno | Aprobada | Los filtros mejoran menos de 0,01, por debajo del margen de 0,02 |
| Ruido: mediana 3 y 5 | Rechazadas | +0,003 y +0,007; sin sal y pimienta no hay valores extremos que quitar |
| Ruido: gaussiano 3 y 5 | Rechazados | +0,003 y +0,004; suavizan bordes sin ganancia |
| Ruido: bilateral (5, 50, 50) | Rechazado | +0,005 y es el más lento |

## Evidencia

`notebooks/b1_preprocesamiento.ipynb` · `resultados/b1_luz.csv` · `resultados/b1_ruido.csv` · `figuras/b1/05_luz.png` · `figuras/b1/06_ruido.png`

Luz (6 fotos oscuras con máscara):

| Opción | Dice | SSIM |
|---|---:|---:|
| Ninguna | 0,533 | 1,000 |
| Gamma | 0,520 | 0,981 |
| Global | 0,526 | 0,955 |
| CLAHE | 0,514 | 0,973 |

Ruido (18 fotos, canal b\*):

| Opción | Dice | SSIM |
|---|---:|---:|
| Ninguno | 0,637 | 1,000 |
| Mediana 3 | 0,640 | 0,981 |
| Mediana 5 | 0,644 | 0,946 |
| Gaussiano 3 | 0,640 | 0,982 |
| Gaussiano 5 | 0,641 | 0,965 |
| Bilateral | 0,642 | 0,962 |

## Decisión

Sin corrección de luz y sin filtro de ruido. La segmentación trabaja sobre b\* directamente.

## Consecuencias

- `preprocesar()` en `src/utils.py` devuelve la imagen sin cambios.
- La regla de A1 "corregir luz" no se aplica para segmentar: con b\*, la luz deja de ser un problema.
- Los huecos y puntos sueltos que quedan después de Otsu se tratan con morfología en B2 (ADR-06).

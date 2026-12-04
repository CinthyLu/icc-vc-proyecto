# Dataset de frutas en percha

Visión por Computador · Universidad Politécnica Salesiana · Sebastián Alvarado, Daniel Pacheco, Fernando Sánchez y Cinthya Ramón.

## Fuente

Fotos propias tomadas con celular en perchas de supermercados, sin trípode y con la luz del local. Cada archivo original se llama `fruta_estado_persona_fecha_número.jpg`, donde `persona` es la inicial de quien tomó la foto (C, D o S).

- 121 fotos tomadas.
- 116 válidas después del control de calidad automático (A1): 3 descartadas por saturación, 1 por borrosa y 1 por duplicada.
- 184 imágenes aumentadas solo a partir de fotos de entrenamiento (A2), hasta llegar a 100 por fruta.

## Clases

| Fruta | Reales | Aumentadas | Total |
|---|---|---|---|
| Banano | 24 | 76 | 100 |
| Mango | 64 | 36 | 100 |
| Manzana | 28 | 72 | 100 |
| **Total** | **116** | **184** | **300** |

Manzana incluye 4 fotos de manzana verde.

## Estructura

| Carpeta | Contenido | Archivos |
|---|---|---|
| `01_original/` | Fotos reales tal como salen del celular, renombradas con su id | 116 |
| `02_estandarizada/` | Lado mayor a 512 px y borde negro hasta 512×512 (JPG) | 300 |
| `03_preprocesada/` | Canal b* de Lab de la imagen estandarizada (PNG) | 300 |
| `04_mascaras/` | Máscara binaria de la segmentación: Otsu, elipse 7×7 y componentes conectados (PNG) | 300 |
| `anotaciones.csv` | Una fila por imagen | 300 filas |

El mismo id une los archivos: `111.jpg`, `111.png` y `mascara_111.png` son la misma imagen. Los ids 001 a 116 son fotos reales y del 117 al 300 son aumentadas.

## Anotaciones

| Columna | Contenido |
|---|---|
| `id` | Código de tres dígitos de la imagen |
| `archivo_origen` | Foto original de la que sale (en las aumentadas, la foto de entrenamiento usada) |
| `fruta` | Clase: banano, mango o manzana |
| `etiquetas` | Todo lo que aparece en la imagen, separado por comas (por ejemplo `mango, naranja`) |
| `tipo` | `real` o `aumentada` |
| `split` | `train`, `val` o `test` |
| `calidad` | Decisión del control de calidad: `conservar` o `corregir luz` |
| `regiones` | Número de regiones de fruta que encontró la segmentación |

Las etiquetas se revisaron foto por foto. Además de las tres clases aparecen naranja (33 imágenes), mandarina (20), piña (12), kiwi (5), tuna (2) y limón (2).

## División

70 / 15 / 15 estratificado por fruta con semilla 0, hecho antes de aumentar. Validación y prueba solo tienen fotos reales.

| Fruta | Train real | Train aumentada | Val | Test |
|---|---|---|---|---|
| Banano | 17 | 76 | 3 | 4 |
| Mango | 45 | 36 | 9 | 10 |
| Manzana | 20 | 72 | 4 | 4 |
| **Total** | **82** | **184** | **16** | **18** |

Aumentación de intensidad baja: brillo ±20, contraste ±10 %, rotación ±5°, escala ±5 %, oclusión del 5 % del área y desenfoque gaussiano 3×3 en la mitad de los casos.

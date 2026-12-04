# ADR-07 · A2 · División y data augmentation

**Responsable:** Daniel Pacheco
**Estado:** aceptada

## Contexto

Quedan 116 fotos válidas (A1): mango 64, manzana 28 y banano 24. El dataset final debe tener 100 imágenes por fruta y la evaluación no puede usar imágenes derivadas de las de entrenamiento.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Aumentar primero y dividir después | Rechazada | Copias de una misma foto caerían en train y en test, y la evaluación saldría inflada |
| Dividir 70/15/15 por fruta y aumentar solo train | Aprobada | Validación y prueba quedan con fotos reales que el modelo nunca vio |
| Intensidad baja | Aprobada | Cubre todo el rango de brillo real con solo 2,4 % de fotos fuera de rango |
| Intensidad media | Rechazada | Misma cobertura, pero 9,8 % de fotos más oscuras o claras que cualquier real |
| Intensidad alta | Rechazada | 14,6 % fuera de rango y deforma el color de la fruta (tonos morados) |

## Evidencia

`notebooks/a2_division_augmentation.ipynb` · `resultados/a2_intensidad.csv` · `resultados/a2_distribucion.csv` · `figuras/a2/01_intensidades.png` · `figuras/a2/02_brillo.png`

| Intensidad | Cobertura del brillo real | Fuera de rango |
|---|---:|---:|
| Baja | 1,00 | 2,4 % |
| Media | 1,00 | 9,8 % |
| Alta | 1,00 | 14,6 % |

## Decisión

División 70/15/15 estratificada por fruta (semilla 0) y augmentation de intensidad **baja** solo en train: brillo ±20, contraste ±10 %, rotación ±5°, escala ±5 %, oclusión del 5 % y desenfoque gaussiano 3×3 en la mitad de las imágenes.

| Fruta | Train | Val | Test | Aumentadas | Por foto de train | Total |
|---|---:|---:|---:|---:|---:|---:|
| Banano | 17 | 3 | 4 | 76 | 4,5 | 100 |
| Mango | 45 | 9 | 10 | 36 | 0,8 | 100 |
| Manzana | 20 | 4 | 4 | 72 | 3,6 | 100 |

## Consecuencias

- El dataset final queda en 300 imágenes, 100 por fruta.
- Banano y manzana dependen más del augmentation (hasta 4,5 variaciones por foto); mango casi no lo necesita.
- Validación y prueba son pequeñas (3 a 10 fotos por fruta), así que sus métricas tienen poca precisión.

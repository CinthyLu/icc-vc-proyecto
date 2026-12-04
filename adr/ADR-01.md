# ADR-01 · A1 · Inventario del núcleo

**Responsable:** Sebastián Alvarado
**Estado:** aceptada

## Contexto

El spike estimaba 88 fotos reales de mango, manzana y banano. Antes de dividir y aumentar hay que saber cuántas fotos hay realmente por fruta, si los nombres siguen el formato `clase_estado_persona_fecha_numero` y si hay fotos repetidas.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Usar solo las 88 del spike | Rechazada | El conteo estaba desactualizado y dejaba fuera fotos reales |
| Todas las fotos de las 3 frutas, sin `manzanaverde` | Rechazada | Pierde 4 fotos de la fruta con menos datos |
| Todas las fotos de las 3 frutas, `manzanaverde` como manzana | Aprobada | El objetivo es localizar la fruta, no distinguir variedades |

## Evidencia

`notebooks/a1_calidad.ipynb` · `resultados/calidad.csv`

| Fruta | C | D | S | Total |
|---|---:|---:|---:|---:|
| Banano | 5 | 0 | 19 | 24 |
| Mango | 3 | 53 | 11 | 67 |
| Manzana | 18 | 0 | 12 | 30 |
| **Total** | **26** | **53** | **42** | **121** |

- 121 de 121 nombres cumplen el formato.
- 1 duplicado por MD5: `manzana_fresca_C_2026-11-08_001` y `_002` son la misma foto.

## Decisión

El núcleo son las 121 fotos de mango, manzana y banano del Drive, con `manzanaverde` contada como manzana. La limpieza se decide en ADR-02.

## Consecuencias

- Manzana pasa de 18 a 30 fotos y banano de 14 a 24, así que el augmentation necesita menos variaciones por foto.
- Mango tiene más del doble de fotos que las otras frutas; la división 70/15/15 debe ser estratificada por fruta (ADR-07).

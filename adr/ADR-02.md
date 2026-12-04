# ADR-02 · A1 · Control de calidad

**Responsable:** Sebastián Alvarado
**Estado:** aceptada

## Contexto

Las fotos se tomaron con distintos celulares y en distintos supermercados. Algunas están oscuras, otras saturadas por la luz y una está repetida. Hay que decidir qué foto se conserva, cuál se corrige y cuál se descarta, sin revisarlas una por una.

## Opciones

| Opción | Decisión | Por qué |
|---|---|---|
| Sin control de calidad | Rechazada | Entrarían fotos saturadas y duplicadas que bajan el Dice y engañan la evaluación |
| Umbrales por percentil y revisión manual | Rechazada | Un percentil siempre marca el mismo porcentaje de fotos aunque todas estén bien; dejaba 24 fotos para revisar a mano |
| Reglas fijas con significado físico y decisión automática | Aprobada | Cada umbral se explica por lo que le pasa a la imagen y no depende de una persona |

## Evidencia

`notebooks/a1_calidad.ipynb` · `resultados/calidad.csv` · `figuras/a1/decisiones.png`

Métricas a 512 px (121 fotos):

| Métrica | Mediana | Máximo |
|---|---:|---:|
| Brillo (media de V) | 140 | 243 |
| Quemados (V ≥ 250) | 0,6 % | 79 % |
| Ruido gaussiano (σ) | 3,0 | 4,5 |
| Sal y pimienta | 0 % | 0,02 % |

- Los quemados tienen un salto claro: 3 fotos entre 76 % y 79 % y la siguiente en 30 %.
- El detector de sal y pimienta marca 2,4 % en una foto con 4 % de ruido artificial y 0 % en las fotos reales.

## Decisión

| Regla | Decisión | Fotos |
|---|---|---:|
| MD5 repetido | Descartar | 1 |
| Quemados > 50 % | Descartar | 3 |
| Nitidez < 1/5 de la mediana de su fruta | Descartar | 1 |
| Sal y pimienta > 0,5 % | Filtrar con mediana | 0 |
| Brillo V < 100 | Corregir luz | 31 |
| Ninguna | Conservar | 85 |

Quedan **116 fotos**: banano 24, mango 64 y manzana 28.

## Consecuencias

- ADR-05: el 26 % de las fotos tiene V < 100, así que la corrección de luz sí se necesita, pero solo en esas fotos.
- ADR-05: el ruido es bajo y no hay sal y pimienta, así que el filtro de ruido debe ser suave o ninguno.
- ADR-07: la división 70/15/15 se hace con las 116 fotos válidas.

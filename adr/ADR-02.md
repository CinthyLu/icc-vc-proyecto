# ADR-02 — A1 — Control de calidad, duplicados y criterios de limpieza

**Responsable:** Sebastián Alvarado  
**Fecha:** 2026-12-02  
**Estado:** Aceptada

## Contexto

El SPIKE exige evaluar la calidad sin referencia del conjunto de imágenes (nitidez por varianza del Laplaciano, brillo por media del canal $V$ en HSV, contraste, ruido estimado $\sigma$, porcentaje de píxeles quemados $\ge 250$ y dominante de color), detectar duplicados exactos mediante hash MD5, definir umbrales de descarte por fuente y generar tanto `resultados/calidad.csv` como la comparativa visual de las 6 peores imágenes (`figuras/a1/peores_6.png`).

Dado que el dataset es pequeño (92 fotos reales en percha) y captura variaciones reales de iluminación, aplicar descartes automáticos agresivos podría eliminar variabilidad útil o reducir aún más las clases minoritarias.

## Opciones evaluadas

1. Fijar umbrales numéricos absolutos y eliminar automáticamente toda imagen fuera de rango.
2. Calcular umbrales estadísticos relativos por fuente (percentiles) para emitir alertas de revisión visual, reservando el descarte automático únicamente para duplicados exactos MD5 o archivos corruptos.
3. No aplicar filtros de calidad ni documentar casos extremos.

## Decisión

Se adopta la **opción 2**:
- **Descarte automático:** únicamente archivos ilegibles o duplicados exactos por MD5.
- **Umbrales de alerta por fuente (`propio`):** definidos por percentiles de la distribución real ($p_{10}$ en nitidez, $p_{90}$ en ruido, $p_{05}$ y $p_{95}$ en brillo, y $p_{95}$ en píxeles quemados) para revisión visual antes de descartar, priorizando corregir subexposición en la Fase B1 (ADR-05) cuando la fruta siga siendo segmentable y descartando solo sobreexposición severa sin detalle recuperable.

## Evidencia

### 1. Duplicados exactos (MD5)
- En `resultados/duplicados_md5.csv` se registraron **0 duplicados exactos** entre las 92 imágenes del núcleo.

### 2. Distribución de métricas sin referencia (`resultados/calidad.csv`, $n = 92$)

| Métrica | Media | Mediana ($p_{50}$) | Desv. Est. | Mínimo | Máximo |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nitidez (var. Laplaciano) | 151.41 | 100.82 | 139.31 | 8.66 | 612.80 |
| Brillo (media canal $V$) | 135.75 | 144.42 | 46.23 | 46.82 | 242.87 |
| Contraste (std gris) | 50.59 | 51.45 | 12.94 | 29.69 | 74.96 |
| Ruido estimado ($\sigma$) | 1.25 | 1.30 | 0.57 | 0.00 | 2.97 |
| Píxeles quemados ($\ge 250$, %) | 6.92% | 1.18% | 15.57% | 0.00% | 79.95% |
| Píxeles oscuros (%) | 1.04% | 0.03% | 2.04% | 0.00% | 13.22% |
| Tono dominante ($H$) | 40.60 | 22.50 | 39.54 | 10.00 | 110.00 |

### 3. Umbrales definidos para la fuente `propio` (`resultados/umbrales_por_fuente.csv`)

| Parámetro | Criterio | Valor umbral (`propio`, $n=92$) |
| :--- | :--- | :---: |
| Nitidez mínima | Percentil 10 (`nitidez_p10_min`) | 36.45 |
| Ruido máximo | Percentil 90 (`ruido_p90_max`) | 1.84 |
| Brillo mínimo | Percentil 5 (`brillo_p05_min`) | 77.27 |
| Brillo máximo | Percentil 95 (`brillo_p95_max`) | 183.80 |
| Píxeles quemados máx. | Percentil 95 (`quemados_p95_max`) | 31.52% |

### 4. Hallazgos clave y revisión visual (`figuras/a1/peores_6.png`)
- **Sobreexposición severa:** existen tomas con hasta 79.95% de píxeles quemados y brillo máximo de 242.87 (visibles en las tomas sobreexpuestas de mango), donde se pierde información de textura y color; son las principales candidatas a descarte tras revisión visual.
- **Baja iluminación:** el percentil 25 de brillo se ubica en 85.57 (con mínimo de 46.82), lo que confirma la pertinencia de evaluar corrección fotométrica (Gamma/CLAHE para $V < 100$) en la Fase B1 (ADR-05) en lugar de descartar estas fotos.
- **Ruido bajo:** el ruido estimado permanece controlado ($\sigma \le 2.97$, $p_{90} = 1.84$).

## Consecuencias

- **Fase A2 (Daniel):** puede consumir `resultados/calidad.csv` para excluir únicamente los casos severamente quemados confirmados visualmente y dividir el resto de fotos limpias en 70/15/15.
- **Fase B1 (Fernando):** dispone de evidencia cuantitativa de que más del 25% del dataset presenta brillo $V < 100$, justificando directamente los experimentos de corrección de luz.

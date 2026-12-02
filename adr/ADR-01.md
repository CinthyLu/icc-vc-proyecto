# ADR-01 — A1 — Inventario del núcleo y validación de nombres

**Responsable:** Sebastián Alvarado  
**Fecha:** 2026-12-02  
**Estado:** Aceptada

## Contexto

El documento SPIKE establece un núcleo experimental congelado para tres frutas separables (mango, manzana y banano) con una estimación inicial de 88 fotografías propias (56 de mango, 18 de manzana y 14 de banano) almacenadas en `data/raw/propio/` bajo la convención `clase_estado_persona_fecha_numero.jpg`. Antes de ejecutar las fases de preprocesamiento, data augmentation y segmentación, se requiere verificar el inventario real disponible, validar el formato de nombres y confirmar la integridad de lectura de los archivos.

## Opciones evaluadas

1. Registrar y auditar manualmente las carpetas y nombres en una hoja de cálculo.
2. Revisar únicamente los conteos globales sin verificar el formato individual ni la legibilidad de cada archivo.
3. Automatizar el inventario mediante `notebooks/a1_calidad.ipynb` sobre `data/raw/propio/`, validando convención de nombres, metadatos básicos, legibilidad con OpenCV y balance real por fruta.

## Decisión

Se adopta la **opción 3** y se congela oficialmente el núcleo real verificado en `data/raw/propio/` con **92 fotografías propias** (excluyendo del núcleo las imágenes de frutas fuera de alcance presentes en la carpeta general de Drive, como aguacate y babaco).

## Evidencia

La ejecución reproducible de `notebooks/a1_calidad.ipynb` generó `resultados/inventario.csv` y `resultados/calidad.csv` con los siguientes resultados reales:

| Fruta | Estimado SPIKE | Encontrado en `propio/` | Diferencia |
| :--- | :---: | :---: | :---: |
| Mango | 56 | 64 | +8 |
| Banano | 14 | 19 | +5 |
| Manzana | 18 | 9 | -9 |
| Desconocida | 0 | 0 | 0 |
| **Total** | **88** | **92** | **+4** |

- **Validación de nombres:** 92/92 archivos cumplen el patrón `clase_estado_persona_fecha_numero.jpg` (0 errores de formato).
- **Integridad de archivos:** 92/92 imágenes se decodifican correctamente con OpenCV (0 errores de lectura).
- **Resolución y peso:** dimensiones entre 3000×3060 px y 4080×4080 px; peso total de 326.42 MB (media de 3.55 MB por imagen; máximo 4.67 MB).
- **Anotaciones del Hito 0 (Sebastián):** se anotaron en `makesense.ai` y convirtieron a máscaras binarias PNG en `data/anotaciones/` 6 imágenes verificadas del núcleo: 4 de banano (`banano_madura_S_2026-11-17_004.png` a `_007.png`) y 2 de mango (`mango_fresca_S_2026-11-17_005.png` y `_006.png`).

## Consecuencias

- **Positivas:** el equipo trabaja sobre un inventario auditado, trazable y sin errores de nombres ni archivos corruptos.
- **Limitaciones:** existe desbalance real entre clases (64 mangos frente a 9 manzanas), lo cual deberá ser compensado explícitamente por la Fase A2 (ADR-07) mediante división estratificada 70/15/15 y *data augmentation* exclusivo en entrenamiento hasta balancear las clases.

# ADR-04 - B1 - Representación y espacios de color

**Responsable:** Fernando Sánchez

**Estado:** PRELIMINAR (18 pares: {'banano': 7, 'mango': 7, 'manzana': 4}; 6 fotos oscuras).

## Contexto

Comparar separación de fruta y fondo al tamaño seleccionado.

## Opciones

Gris, H, S, a* y b* con Otsu directo. RGB se mide como complemento de la rúbrica, fuera de la selección principal. Los histogramas normalizados usan las máscaras solo como referencia descriptiva.

## Evidencia

| Opción | n | Dice | ms/foto | SSIM |
| --- | ---: | ---: | ---: | ---: |
| gris | 18 | 0.4478 | 14.5337 | - |
| H | 18 | 0.0183 | 15.6441 | - |
| S | 18 | 0.5630 | 15.0441 | - |
| a* | 18 | 0.4125 | 16.8135 | - |
| b* | 18 | 0.6381 | 17.8570 | - |
| R | 18 | 0.5070 | 15.1880 | - |
| G | 18 | 0.4303 | 16.5682 | - |
| B | 18 | 0.1569 | 14.9668 | - |

[Figura](../figuras/b1/04_histogramas.png) y [cuaderno](../notebooks/b1_preprocesamiento.ipynb).

## Decisión y justificación

**b***. La selección usa el máximo Dice como referencia; si la diferencia es menor a 0,02, se prefiere la alternativa más rápida en la matriz principal. El tiempo excluye carga, visualización y cálculo de métricas. No se invierte Otsu usando la máscara real.

b* obtuvo 0,6381 frente a 0,5630 de S, el siguiente canal de la matriz principal. El mejor complemento RGB fue R (0,5070). El resultado favorece b* para separar fruta y fondo en este conjunto bajo la polaridad fija, no como regla universal.

## Consecuencias

Fijar este canal y THRESH_BINARY en ADR-05. La muestra actual no es una prueba independiente y puede tener cobertura desigual de anotación. Reejecutar B1 y actualizar la decisión al contar con 8 pares válidos por clase.

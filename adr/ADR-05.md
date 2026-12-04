# ADR-05 - B1 - Filtros de luz y ruido

**Responsable:** Fernando Sánchez

**Estado:** PRELIMINAR (18 pares: {'banano': 7, 'mango': 7, 'manzana': 4}; 6 fotos oscuras).

## Contexto

Comprobar si la corrección recupera separación y si el filtrado mejora Dice sin degradar innecesariamente la imagen.

## Opciones

Luz sobre V antes de extraer el canal: ninguna, gamma 0,7, ecualización global y CLAHE 2,0 (8x8), solo con V original < 100. Ruido después de extraer el canal: ninguno, mediana 3/5, gaussiano 3/5 sigma 0, bilateral (5,50,50); media 3x3 como complemento.

## Evidencia

| Opción | n | Dice | ms/foto | SSIM |
| --- | ---: | ---: | ---: | ---: |
| ninguna | 6 | 0.5375 | 14.3688 | 1.0000 |
| gamma | 6 | 0.5221 | 18.2425 | 0.9781 |
| global | 6 | 0.5281 | 17.1030 | 0.9504 |
| CLAHE | 6 | 0.5180 | 20.5604 | 0.9720 |

[Figura](../figuras/b1/05_luz.png) y [cuaderno](../notebooks/b1_preprocesamiento.ipynb).

**Ruido:**

| Opción | n | Dice | ms/foto | SSIM |
| --- | ---: | ---: | ---: | ---: |
| ninguno | 18 | 0.6381 | 15.4217 | 1.0000 |
| mediana3 | 18 | 0.6399 | 15.6862 | 0.9850 |
| mediana5 | 18 | 0.6427 | 17.6410 | 0.9616 |
| gauss3 | 18 | 0.6396 | 16.2668 | 0.9860 |
| gauss5 | 18 | 0.6408 | 17.0329 | 0.9739 |
| bilateral | 18 | 0.6415 | 18.1708 | 0.9713 |
| media3 | 18 | 0.6401 | 16.1208 | 0.9774 |

[Comparativa de ruido](../figuras/b1/06_ruido.png). SSIM usa como referencia el canal original al tamaño de trabajo, no una imagen ideal sin ruido.

## Decisión y justificación

**Luz: ninguna; ruido: ninguno.** La selección usa el máximo Dice como referencia; si la diferencia es menor a 0,02, se prefiere la alternativa más rápida en la matriz principal. El tiempo excluye carga, visualización y cálculo de métricas. No se invierte Otsu usando la máscara real.

La línea base de luz tuvo el mayor Dice (0,5375; seis fotos oscuras). Mediana 5 elevó el Dice de ruido de 0,6381 a 0,6427; la mejora de 0,0046 no compensa el coste adicional. Media 3x3 obtuvo 0,6401.

## Consecuencias

Entregar el orden y los parámetros a B2; no integrar cambios en su cuaderno. La muestra actual no es una prueba independiente y puede tener cobertura desigual de anotación. Reejecutar B1 y actualizar la decisión al contar con 8 pares válidos por clase.

# ADR-03 - B1 - Tamaño de trabajo

**Responsable:** Fernando Sánchez

**Estado:** PRELIMINAR (18 pares: {'banano': 7, 'mango': 7, 'manzana': 4}; 6 fotos oscuras).

## Contexto

Comparar pérdida de detalle y coste al reducir la imagen.

## Opciones

Gris + Otsu a resolución original, 256, 512 y 768 px. INTER_AREA mantiene la proporción; INTER_NEAREST proyecta la predicción a la rejilla original para puntuar contra la misma referencia.

## Evidencia

| Opción | n | Dice | ms/foto | SSIM |
| --- | ---: | ---: | ---: | ---: |
| original | 18 | 0.4455 | 22.7023 | - |
| 256 | 18 | 0.4533 | 45.1926 | - |
| 512 | 18 | 0.4495 | 26.2214 | - |
| 768 | 18 | 0.4478 | 18.1387 | - |

[Figura](../figuras/b1/01_tamano.png) y [cuaderno](../notebooks/b1_preprocesamiento.ipynb).

## Decisión y justificación

**768**. La selección usa el máximo Dice como referencia; si la diferencia es menor a 0,02, se prefiere la alternativa más rápida en la matriz principal. El tiempo excluye carga, visualización y cálculo de métricas. No se invierte Otsu usando la máscara real.

768 px fue la opción más rápida en esta corrida (18,14 ms/foto). El Dice de 256 px fue mayor por 0,0055, por debajo del margen de desempate. Los tiempos son locales y pueden variar entre corridas.

### Comprobación con uno y ocho hilos

Sobre los mismos 18 pares (de 24 previstos), se calentó cada configuración y se midieron ocho repeticiones por foto, rotando e invirtiendo el orden. Con OpenCV 5.1.0, se cronometró redimensionado (cuando aplica), gris y Otsu con perf_counter(), sin lectura del JPG, cálculo de Dice ni proyección para evaluación. Los ocho hilos eran el valor predeterminado en el entorno de la comprobación.

| Tamaño | 1 hilo: media / mediana (ms/foto) | 8 hilos: media / mediana (ms/foto) |
| --- | ---: | ---: |
| Original | 18,44 / 17,96 | 16,31 / 15,47 |
| 256 px | 32,58 / 31,50 | 37,69 / 33,87 |
| 512 px | 35,87 / 34,58 | 17,62 / 16,71 |
| 768 px | 39,85 / 38,11 | 13,07 / 12,34 |

Con ocho hilos, 768 px fue la opción más rápida; con uno, 256 px fue la opción reducida más rápida y el original fue el más rápido en conjunto. Se conserva la selección preliminar de 768 px para el entorno experimental utilizado. No implica una ventaja de rendimiento en otras computadoras ni con otra configuración de hilos. La comprobación no reemplaza los resultados de la corrida original.

## Consecuencias

Fijar este lado máximo en ADR-04. La muestra actual no es una prueba independiente y puede tener cobertura desigual de anotación. Reejecutar B1 y actualizar la decisión al contar con 8 pares válidos por clase.

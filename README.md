# DIG06-JIASC2026-
Jornadas de Ivnestigación Aplicada en Simulación Computacional UV-UTA
Simulaciones, datos y código del paper "¿Cuántas simulaciones son suficientes?" — análisis probabilístico de un talud en escenarios extremos con Slide2 (DIG06, UV–UTA, JIASC 2026).


# ¿Cuántas simulaciones son suficientes?

**Análisis probabilístico de la estabilidad de taludes en situaciones extremas**

Repositorio abierto del proyecto del curso DIG06 Simulación Computacional (Doctorado en Ingeniería Aplicada a Situaciones Extremas, Universidad de Valparaíso – Universidad de Tarapacá), presentado en JIASC 2026.

Estudiamos cuántas simulaciones hacen falta para estimar la probabilidad de falla $P_f$ de un talud con una precisión dada. Usamos el talud de referencia de Griffiths, Huang y Fenton (2009), analizado en Slide2 (Rocscience) bajo cuatro escenarios: estático, sísmico, nivel freático alto y combinado. También comparamos Monte Carlo con Latin Hypercube Sampling y medimos el costo de cada simulación, con y sin variabilidad espacial.

**Respuesta corta:** no hay un número fijo. Depende de $P_f$: para un error relativo de 10 % se necesitan unas $100/P_f$ simulaciones. Por eso recomendamos simular por bloques hasta alcanzar la precisión exigida.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `modelo/` | Modelos de Slide2 (`.slmd`), resultados de cada corrida y CSV exportados |
| `analisis/` | Scripts de análisis y figuras |
| `paper/` | Artículo (`.tex` y PDF) y figuras |
| `presentacion/` | Láminas de JIASC 2026 |

Equivalencia entre archivos y escenarios del paper: ver `modelo/leeme.txt`.

## Cómo reproducir

1. Abrir un modelo `.slmd` en Slide2 (versión 9 o superior) y correr *Compute*.
2. Exportar los resultados con *Statistics → Export Statistics Data*, o usar los CSV incluidos.
3. Correr los scripts de `analisis/` para regenerar tablas y figuras.

## Licencia

Datos y modelos: CC BY 4.0. Código: MIT.

## Cómo citar

Arriagada-Triana, J. A. (2026). ¿Cuántas simulaciones son suficientes? Análisis probabilístico de la estabilidad de taludes en situaciones extremas. JIASC 2026, Universidad de Valparaíso – Universidad de Tarapacá.

Contacto: jorge.arriagada@uv.cl


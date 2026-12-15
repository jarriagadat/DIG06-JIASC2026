# ¿Cuántas simulaciones son suficientes?

**Análisis probabilístico de la estabilidad de taludes en situaciones extremas**

Simulaciones, datos y código del artículo presentado en las Jornadas de Investigación Aplicada en Simulación Computacional (JIASC 2026). El trabajo es el proyecto del curso DIG06 Simulación Computacional, del Doctorado en Ingeniería Aplicada a Situaciones Extremas (Universidad de Valparaíso – Universidad de Tarapacá).

Estudiamos cuántas simulaciones hacen falta para estimar la probabilidad de falla $P_f$ de un talud con una precisión dada.
- **Talud:** el de referencia de Griffiths, Huang y Fenton (2009), analizado en Slide2 (Rocscience).
- **Escenarios:** estático, sísmico, nivel freático alto y combinado.
- **Comparaciones:** Monte Carlo contra Latin Hypercube Sampling, y el costo de cada simulación con y sin variabilidad espacial (RLEM).

**Respuesta corta:** no hay un número fijo, porque depende de $P_f$. Para un error relativo de 10 % se necesitan unas $100/P_f$ simulaciones. Por eso recomendamos simular por bloques hasta alcanzar la precisión exigida.

## Contenido

Todo está dentro de [`DIG06-JIASC2026/`](DIG06-JIASC2026/). Su [README](DIG06-JIASC2026/README.md) trae los resultados, la tabla de modelos y los pasos para reproducir.

| Carpeta | Qué hay |
|---|---|
| [`modelos/`](DIG06-JIASC2026/modelos/) | 13 modelos de Slide2 (`.slmd`) y el modelo de referencia |
| [`resultados/`](DIG06-JIASC2026/resultados/) | CSV exportado y `.enginelog` de cada corrida; `resumen_corridas.csv` (Bishop y Morgenstern–Price) |
| [`scripts/`](DIG06-JIASC2026/scripts/) | Python: tablas, figuras del paper, sesgo de la regla de parada, verificación del sustituto |
| [`figuras/`](DIG06-JIASC2026/figuras/) | Figuras que generan los scripts |
| [`paper/`](DIG06-JIASC2026/paper/) | Artículo (`.tex` y PDF, plantilla IEEE Access) con sus figuras |

## Cómo reproducir

1. Abrir un modelo `.slmd` en Slide2 (versión 9 o superior) y correr *Compute*. También se pueden usar directamente los CSV incluidos.
2. Instalar las dependencias y correr los scripts:

   ```bash
   cd DIG06-JIASC2026
   pip install -r requirements.txt
   python scripts/resumen_corridas.py
   ```

## Licencia

- Código (`scripts/`): MIT.
- Datos, modelos, figuras y texto: CC BY 4.0.

Ver [`LICENSE`](LICENSE).

## Cómo citar

Arriagada-Triana, J. A. (2026). ¿Cuántas simulaciones son suficientes? Análisis probabilístico de la estabilidad de taludes en situaciones extremas. JIASC 2026, Universidad de Valparaíso – Universidad de Tarapacá.

Contacto: jorge.arriagada@uv.cl

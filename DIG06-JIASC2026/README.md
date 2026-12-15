# ¿Cuántas simulaciones son suficientes?
### Análisis probabilístico de la estabilidad de taludes en situaciones extremas

**Jorge A. Arriagada-Triana** · Doctorado en Ingeniería Aplicada a Situaciones Extremas, Universidad de Valparaíso – Universidad de Tarapacá
Curso DIG06 Simulación Computacional (Prof. Rodrigo Salas) · Jornadas JIASC 2026

Este repositorio reúne los modelos, los resultados exportados y los scripts del artículo. La idea es que cualquiera pueda revisar cada número del paper y regenerar cada figura.

---

## La pregunta en una línea

En un mismo talud de referencia (Griffiths, Huang y Fenton, 2009), el número de simulaciones necesario para estimar la probabilidad de falla $P_f$ con 10 % de error relativo va de **menos de 10** (escenario combinado sismo + nivel freático alto) a **unos 10 millones** (estático). Una regla fija *a priori* no garantiza la precisión.

## Resultados principales

| Corrida | N | Fallas | $\hat P_f$ | Simulaciones necesarias (COV 10 %) |
|---|---|---|---|---|
| A (verificación, exacta 26.95 %) | 1 000 | 269 / 258 | 26.9 % (LHS) / 25.8 % (MC) | ~270 |
| B1 estático | 10⁶ | 10 | 0.001 % | ~10⁷ |
| B2a sismo $k_h=0.1$ | 10 000 | 319 | 3.19 % | ~3 000 |
| B2b sismo $k_h=0.2$ | 10 000 | 5 081 | 50.8 % | ~100 |
| B3 nivel freático alto | 10 000 | 7 608 | 76.1 % | ~30 |
| B4a / B4b combinado | 10 000 | 9 988 / 10 000 | 99.9 % / 100 % | < 10 |
| B2b con RLEM (iso / aniso) | 1 000 | 547 / 595 | 54.7 % / 59.5 % | ~80 / ~70 |

- **LHS frente a MC:** reduce la varianza hasta ~8 000 veces con una variable aleatoria, pero solo 2–4 veces con dos.
- **Costo:** ~50–100 µs por simulación con superficie fija; 0.28 s con variabilidad espacial (RLEM), unas 6 000 veces más.
- **Índice β:** en B1, $\Phi(-\beta_{LN})$ y $\Phi(-\beta_N)$ sobreestiman la $P_f$ observada con 10⁶ simulaciones 5 y 68 veces.

La tabla completa (13 corridas × Bishop y Morgenstern–Price) está en [`resultados/resumen_corridas.csv`](resultados/resumen_corridas.csv).

## Estructura

```
DIG06-JIASC2026/
├── paper/            Artículo en LaTeX (plantilla IEEE Access) y PDF compilado
│   └── figuras/      Figuras usadas en el paper
├── modelos/          Modelos de Slide2 (.slmd), uno por corrida
├── resultados/       Una carpeta por corrida: CSV exportado de Slide2 + .enginelog (tiempos)
│   ├── figuras_MC_LHS/replicas_MC_LHS.csv   Réplicas MC frente a LHS (R = 2 000)
│   └── resumen_corridas.csv                 Resumen de todas las corridas
├── scripts/          Scripts de Python que generan el resumen y las figuras
└── figuras/          Salida de los scripts (paper y presentación)
```

### Modelos (Slide2 9.045)

| Archivo | Descripción |
|---|---|
| `modelo_A1.slmd`, `modelo_A2.slmd` | No drenado ($\phi = 0$), $s_u$ lognormal (43 kPa, COV 0.5); LHS y MC, N = 1 000 |
| `modelo_B1_LHS.slmd` | $c'$–$\phi'$ lognormales, estático, N = 10 000 |
| `modelo_B1_LHS_N1M.slmd` | Igual que B1, N = 10⁶ |
| `modelo_B1rho_LHS.slmd` | B1 con $\rho_{c'\phi'} = -0.5$ |
| `modelo_B2a_LHS.slmd`, `modelo_B2b_LHS.slmd` | Sismo pseudoestático, $k_h$ = 0.1 y 0.2 |
| `modelo_B3_LHS.slmd` | Nivel freático alto |
| `modelo_B4a_LHS.slmd`, `modelo_B4b_LHS.slmd` | Nivel freático alto + sismo, $k_h$ = 0.1 y 0.2 |
| `modelo_B2b_RLEM_N100.slmd` | B2b con campos aleatorios, isotrópico, N = 100 (exploratoria) |
| `modelo_B2b_RLEM_N1000.slmd` | B2b con campos aleatorios, isotrópico ($\theta_x = \theta_y = 10$ m), N = 1 000 |
| `modelo_B2b_RLEM_N1000_aniso.slmd` | B2b con campos aleatorios, anisotrópico ($\theta_x = 20$ m, $\theta_y = 2$ m), N = 1 000 |
| `modelo_ref.slmd` | Geometría de referencia |

Configuración común: superficies circulares (búsqueda *Auto Refine*), 40 dovelas, tolerancia 0.005, Bishop simplificado (principal) y GLE/Morgenstern–Price (control), semilla 10116. Escenarios B con *Global Minimum*; RLEM con *Overall Slope* y correlación Markoviana.

### Scripts

| Script | Genera |
|---|---|
| `resumen_corridas.py` | `resultados/resumen_corridas.csv` (N, fallas, $\hat P_f$, IC de Wilson, COV, β, $N_{req}$, tiempos) |
| `fig03_ridgeline.py` | Fig. 3: distribución del FS por escenario |
| `fig04_scatter_c_phi.py` | Fig. 4: simulaciones en el plano $c'$–$\phi'$ |
| `fig06_convergencia_A.py` | Fig. 6 (derecha): convergencia del Modelo A con $N_{req}$ |
| `fig07_convergencia_B.py` | Fig. 7: convergencia de los escenarios B |
| `fig08_N_requerido.py` | Fig. 8: simulaciones necesarias frente a usadas |
| `fig09_MC_vs_LHS.py` | Fig. 9: dispersión de $\hat P_f$ con réplicas (y la curva teórica de $N_{req}$) |
| `regla_parada_sesgo.py` | Sesgo y COV real de la regla de parada por bloques (20 000 repeticiones) |
| `verificacion_sustituto.py` | Clasificación FS < 1 del sustituto polinomial frente a Slide2 |
| `pres_*.py` | Figuras de la presentación |

## Cómo reproducir

```bash
pip install -r requirements.txt
cd scripts
python resumen_corridas.py      # primero: los demás leen el resumen
python fig03_ridgeline.py       # y así con cada figura
```

Para el paper: compilar `paper/Simulacion_Computacional.tex` con pdfLaTeX (requiere `ieeeaccess.cls`, incluido). Los modelos `.slmd` se abren con Slide2 de Rocscience.

## Pendientes y notas

- El script que generó `replicas_MC_LHS.csv` (réplicas con el sustituto polinomial) aún no está en el repositorio; el CSV con los resultados sí.
- `A1_histograma_FS.png` se generó en una etapa anterior del proyecto; `CASOS_A1A2.png` y `talud_benchmark.png` son capturas de Slide2.
- Los resultados binarios de Slide2 (`.p01`, `.s01`) no se incluyen por tamaño; se regeneran al recalcular cada modelo.
- No se incluyen PDFs de las referencias, que tienen derechos de autor.

## Cita

> J. A. Arriagada-Triana, "¿Cuántas simulaciones son suficientes? Análisis probabilístico de la estabilidad de taludes en situaciones extremas," Curso DIG06 Simulación Computacional, Doctorado en Ingeniería Aplicada a Situaciones Extremas UV–UTA, 2026.

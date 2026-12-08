## Tabla 1 -- Balance por tramo (3 ciclos x 2 tramos x 3 corrientes = 18 filas)

Corrida fresca de `ciclar(J,3)` (misma que usa `P28_ciclado.py` para las Fig. 1 y 2), no viene de los .npz de 35 ciclos. `difusion_integrada_mL`/`arrastre_integrado_mL`: agua movida por cada mecanismo EN ESE TRAMO (signo +x hacia el ánodo). `mecanismo_dominante`: cuál de los dos es mayor en valor absoluto, en ese tramo puntual (no confundir con `mecanismo_dominante()` de P28_ciclado.py, que suma todos los tramos de un mismo tipo).

| J_Apm2 | ciclo | tramo | error_balance_pct | error_vs_flujo_bruto_pct | difusion_integrada_mL | arrastre_integrado_mL | mecanismo_dominante |
|---|---|---|---|---|---|---|---|
| 250 | 1 | carga | 0.15 | 0.002251 | -0.6268 | 0.2805 | difusión |
| 250 | 1 | descarga | 0.56 | 0.0035 | -0.382 | -0.2683 | difusión |
| 250 | 2 | carga | 0.57 | 0.006866 | -0.6244 | 0.2803 | difusión |
| 250 | 2 | descarga | 0.56 | 0.003504 | -0.3829 | -0.2684 | difusión |
| 250 | 3 | carga | 0.58 | 0.00687 | -0.6248 | 0.2803 | difusión |
| 250 | 3 | descarga | 0.56 | 0.003506 | -0.3838 | -0.2684 | difusión |
| 500 | 1 | carga | 0.06 | 0.001044 | -0.749 | 0.5729 | difusión |
| 500 | 1 | descarga | 0.54 | 0.005562 | -0.2639 | -0.5228 | arrastre |
| 500 | 2 | carga | 0.53 | 0.02506 | -0.7455 | 0.5723 | difusión |
| 500 | 2 | descarga | 0.54 | 0.00555 | -0.2648 | -0.5229 | arrastre |
| 500 | 3 | carga | 0.53 | 0.025011 | -0.7457 | 0.5723 | difusión |
| 500 | 3 | descarga | 0.54 | 0.005539 | -0.2658 | -0.5231 | arrastre |
| 1000 | 1 | carga | 8.97 | 0.08239 | -1.0565 | 1.2035 | arrastre |
| 1000 | 1 | descarga | 0.33 | 0.005385 | -0.0405 | -0.9902 | arrastre |
| 1000 | 2 | carga | 0.38 | 0.022718 | -0.9314 | 1.176 | arrastre |
| 1000 | 2 | descarga | 0.38 | 0.005583 | -0.0386 | -0.9896 | arrastre |
| 1000 | 3 | carga | 0.38 | 0.022711 | -0.9313 | 1.176 | arrastre |
| 1000 | 3 | descarga | 0.38 | 0.005579 | -0.0389 | -0.9897 | arrastre |

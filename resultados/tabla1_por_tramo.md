## Tabla 1 -- Balance por tramo (3 ciclos x 2 tramos x 3 corrientes = 18 filas)

Corrida fresca de `ciclar(J,3)` (misma que usa `P28_ciclado.py` para las Fig. 1 y 2), no viene de los .npz de 35 ciclos. `difusion_integrada_mL`/`arrastre_integrado_mL`: agua movida por cada mecanismo EN ESE TRAMO (signo +x hacia el ánodo). `mecanismo_dominante`: cuál de los dos es mayor en valor absoluto, en ese tramo puntual (no confundir con `mecanismo_dominante()` de P28_ciclado.py, que suma todos los tramos de un mismo tipo).

| J_Apm2 | ciclo | tramo | error_balance_pct | error_vs_flujo_bruto_pct | difusion_integrada_mL | arrastre_integrado_mL | mecanismo_dominante |
|---|---|---|---|---|---|---|---|
| 250 | 1 | carga | 0.17 | 0.002434 | -0.625 | 0.2763 | difusión |
| 250 | 1 | descarga | 0.58 | 0.00359 | -0.3838 | -0.2645 | difusión |
| 250 | 2 | carga | 0.59 | 0.006943 | -0.6226 | 0.2761 | difusión |
| 250 | 2 | descarga | 0.58 | 0.003592 | -0.3847 | -0.2646 | difusión |
| 250 | 3 | carga | 0.59 | 0.006945 | -0.6231 | 0.2761 | difusión |
| 250 | 3 | descarga | 0.58 | 0.003594 | -0.3856 | -0.2646 | difusión |
| 500 | 1 | carga | 0.1 | 0.001819 | -0.7454 | 0.5642 | difusión |
| 500 | 1 | descarga | 0.55 | 0.005577 | -0.2673 | -0.5156 | arrastre |
| 500 | 2 | carga | 0.54 | 0.024243 | -0.742 | 0.5636 | difusión |
| 500 | 2 | descarga | 0.55 | 0.005565 | -0.2682 | -0.5157 | arrastre |
| 500 | 3 | carga | 0.54 | 0.024193 | -0.7422 | 0.5636 | difusión |
| 500 | 3 | descarga | 0.55 | 0.005553 | -0.2692 | -0.5158 | arrastre |
| 1000 | 1 | carga | 20.67 | 0.213631 | -1.055 | 1.1859 | arrastre |
| 1000 | 1 | descarga | 0.33 | 0.005432 | -0.0471 | -0.9774 | arrastre |
| 1000 | 2 | carga | 0.38 | 0.023932 | -0.9278 | 1.1584 | arrastre |
| 1000 | 2 | descarga | 0.39 | 0.005598 | -0.0453 | -0.9769 | arrastre |
| 1000 | 3 | carga | 0.38 | 0.023924 | -0.9277 | 1.1584 | arrastre |
| 1000 | 3 | descarga | 0.39 | 0.005593 | -0.0457 | -0.977 | arrastre |

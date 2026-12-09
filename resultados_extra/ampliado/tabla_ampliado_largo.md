## Extra A: tramos de 2 h vs. 30 min

Caso '2h': 6 ciclos nuevos, tramos de 7200 s, régimen estable = últimos 3 ciclos (4-6). Caso '30min_referencia': leído de resultados/P28_n35_J*.npz (ya existente, NO se recalculó), 35 ciclos, régimen estable = ciclos 10-35 (26 ciclos -- ventana más grande que la del caso '2h' porque esa corrida ya estaba hecha con más ciclos).

`diff_rel_*_pct` = (2h - 30min_referencia) / 30min_referencia * 100.

`agua_neta_mL_ciclo` y sus diff_rel NO son en igualdad de condiciones (un ciclo de 2h dura 4x un ciclo de 30 min). `agua_neta_mL_hora` SÍ normaliza por duración del ciclo (mL ganados por el catolito por cada hora de operación, carga+descarga) y es la comparación en igualdad de condiciones que se pidió.

`deriva_estable_pct`: variación punta a punta DENTRO de la ventana de 3 ciclos usada como 'estable' -- con solo 3 ciclos es una muestra chica; si es grande, significa que esos 3 ciclos probablemente no alcanzaron a asentarse del todo.

| J_Apm2 | caso | tramo_s | difusion_neta_mL_ciclo | arrastre_neto_mL_ciclo | agua_neta_mL_ciclo | agua_neta_mL_hora | cambio_volumen_pct_final | error_balance_max_pct | deriva_estable_pct | diff_rel_difusion_pct | diff_rel_arrastre_pct | diff_rel_agua_neta_ciclo_pct | diff_rel_agua_neta_hora_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500 | 2h | 7200.0 | -4.1332 | 0.1875 | 3.9456 | 0.9864 | 4.7 | 0.58 | 1.02 | 299.78 | 307.6 | 299.42 | -0.15 |
| 500 | 30min_referencia | 1800.0 | -1.0339 | 0.046 | 0.9878 | 0.9878 | 6.8771 | 0.56 | 3.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1000 | 2h | 7200.0 | -3.949 | 0.7277 | 3.2213 | 0.8053 | 3.9304 | 25.38 | 0.44 | 303.08 | 305.69 | 302.5 | 0.62 |
| 1000 | 30min_referencia | 1800.0 | -0.9797 | 0.1794 | 0.8003 | 0.8003 | 5.6102 | 20.67 | 1.37 | 0.0 | 0.0 | 0.0 | 0.0 |

## Extra B: humedad del H2 del canal (RH)

J = 500 A/m2, tramos de 30 min (igual que el caso nuevo normal) en los 12 ciclos nuevos; régimen estable = últimos 3 ciclos (10-12). Fila 'RH=1': leída de resultados/P28_n35_J500.npz (ya existente, NO se recalculó), régimen estable = ciclos 10-35 (26 ciclos -- ventana distinta a la de las filas RH=0.8/0.5, que solo tienen 12 ciclos corridos).

`diff_rel_*_pct` = (RH=0.8 o 0.5 - RH=1) / RH=1 * 100. Acá SÍ es en igualdad de condiciones (mismos 30 min por tramo en las 3 filas), por eso no se agrega columna 'por hora'.

RH=0.8 y RH=0.5 están dentro del rango documentado como válido para la isoterma de sorción del modelo (0 <= actividad <= 1, rfbmodel1D/cells/methods/return_lambda_eq.py:71,75); no hay evidencia en el código de que haya sido calibrada/validada experimentalmente en ese extremo -- eso es 'no verificable' con lo que hay en el repo.

| J_Apm2 | humedad_RH | caso | difusion_neta_mL_ciclo | arrastre_neto_mL_ciclo | agua_neta_mL_ciclo | cambio_volumen_pct_final | error_balance_max_pct | deriva_estable_pct | diff_rel_difusion_pct | diff_rel_arrastre_pct | diff_rel_agua_neta_pct | diff_rel_cambio_volumen_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500 | 1.0 | RH=1 (referencia, ya existente) | -1.0339 | 0.046 | 0.9878 | 6.8771 | 0.56 | 3.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 500 | 0.8 | RH=0.8 | 0.8772 | 0.0251 | -0.9023 | -2.1655 | 0.54 | 0.0 | -184.85 | -45.42 | -191.35 | -131.49 |
| 500 | 0.5 | RH=0.5 | 1.6392 | 0.0237 | -1.6629 | -3.9913 | 0.68 | 0.0 | -258.55 | -48.44 | -268.34 | -158.04 |

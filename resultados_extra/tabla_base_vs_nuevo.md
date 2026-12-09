## Caso base (código recibido) vs. caso nuevo (lo agregado)

CASO BASE = `P28_inicio.py` + `rfbmodel1D` tal cual se recibieron: 1 ciclo, volumen del tanque constante POR CONSTRUCCIÓN del modelo (`tank_residual`, `dae_residual_full_cell.py:325`, `res_view[:,4]=yp_tank[4]` fuerza dV/dt=0 -- por eso `cambio_volumen_35ciclos_pct_caso_base` es 0% por definición, no un resultado medido). CASO NUEVO = `ciclar(J,35)` + `aplicar_estrategia` + Tabla 2.

`agua_ciclo1_mL_caso_base`: agua ganada por el catolito al final del ciclo 1 (cara interior 1 + corrección de inventario, igual método que `P28_inicio.py`).

`agua_ciclo_estable_mL_caso_nuevo`: misma convención que `resultados/tabla_agua_ciclo.csv` (columna `agua_por_ciclo_estable_mL`): promedio del agua ganada POR CADA ciclo, en los ciclos 10 a 35.

`diferencia_relativa_pct` = (estable - ciclo1) / ciclo1 * 100.

`agua_dia_*_caso_nuevo` y `costo_clp_dia_*_caso_nuevo`: leídos de `resultados/tabla2_dia.csv` (fila theta=1%, no se recalculan aquí; `agua_dia_*` no depende de theta, ver esa tabla).

| J_Apm2 | agua_ciclo1_mL_caso_base | agua_ciclo_estable_mL_caso_nuevo | diferencia_relativa_pct | cambio_volumen_35ciclos_pct_caso_base | cambio_volumen_35ciclos_pct_caso_nuevo | agua_dia_mL_celda_caso_base | costo_clp_dia_celda_caso_base | agua_dia_mL_celda_caso_nuevo | costo_clp_dia_celda_caso_nuevo |
|---|---|---|---|---|---|---|---|---|---|
| 250 | 1.0001 | 1.0241 | 2.395 | 0.0 | 7.1261 | no disponible | no disponible | 9.216 | 0.02048383 |
| 500 | 0.9679 | 0.9878 | 2.058 | 0.0 | 6.8771 | no disponible | no disponible | 8.891 | 0.01975957 |
| 1000 | 0.8988 | 0.8003 | -10.959 | 0.0 | 5.6102 | no disponible | no disponible | 7.203 | 0.01600842 |

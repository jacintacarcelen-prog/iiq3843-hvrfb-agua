## Tabla -- Sin estrategia vs. con estrategia (35 ciclos)

Nombres de columna descriptivos (`sin_estrategia`/`con_estrategia`): la definición formal de "caso base" y "caso nuevo" todavía no la confirma el profesor. `diferencia_relativa_pct` = cuánto reduce la estrategia el máximo desvío de V/V0 alcanzado.

**Ojo al leer esta tabla:** con estrategia, `V_max_pct_con_estrategia` queda en ≈theta_pct **por construcción** (`aplicar_estrategia` repone apenas se cruza el umbral, así que el máximo que se alcanza a ver es, por diseño, cercano a theta). Por lo tanto `diferencia_relativa_pct` no es un resultado físico independiente del modelo -- es, en gran parte, una consecuencia directa de haber elegido ese theta, no un hallazgo sobre la estrategia en sí.

| J_Apm2 | theta_pct | V_max_pct_sin_estrategia | V_max_pct_con_estrategia | correcciones_sin_estrategia | correcciones_con_estrategia | volumen_movido_mL_sin_estrategia | volumen_movido_mL_con_estrategia | diferencia_relativa_pct |
|---|---|---|---|---|---|---|---|---|
| 250 | 1.0 | 7.126 | 1.0 | 0 | 7 | 0.0 | 35.4632 | 85.97 |
| 250 | 5.0 | 7.126 | 4.98 | 0 | 1 | 0.0 | 25.0836 | 30.12 |
| 500 | 1.0 | 6.877 | 0.997 | 0 | 6 | 0.0 | 30.5302 | 85.51 |
| 500 | 5.0 | 6.877 | 4.996 | 0 | 1 | 0.0 | 25.4007 | 27.35 |
| 1000 | 1.0 | 5.61 | 0.987 | 0 | 5 | 0.0 | 25.6349 | 82.41 |
| 1000 | 5.0 | 5.61 | 4.994 | 0 | 1 | 0.0 | 25.3752 | 10.99 |

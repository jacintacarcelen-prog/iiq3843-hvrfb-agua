## Tabla -- Sin estrategia vs. con estrategia (35 ciclos)

Nombres de columna descriptivos (`sin_estrategia`/`con_estrategia`): la definición formal de "caso base" y "caso nuevo" todavía no la confirma el profesor. `diferencia_relativa_pct` = cuánto reduce la estrategia el máximo desvío de V/V0 alcanzado.

**Ojo al leer esta tabla:** con estrategia, `V_max_pct_con_estrategia` queda en ≈theta_pct **por construcción** (`aplicar_estrategia` repone apenas se cruza el umbral, así que el máximo que se alcanza a ver es, por diseño, cercano a theta). Por lo tanto `diferencia_relativa_pct` no es un resultado físico independiente del modelo -- es, en gran parte, una consecuencia directa de haber elegido ese theta, no un hallazgo sobre la estrategia en sí.

| J_Apm2 | theta_pct | V_max_pct_sin_estrategia | V_max_pct_con_estrategia | correcciones_sin_estrategia | correcciones_con_estrategia | volumen_movido_mL_sin_estrategia | volumen_movido_mL_con_estrategia | diferencia_relativa_pct |
|---|---|---|---|---|---|---|---|---|
| 250 | 1.0 | 7.124 | 1.0 | 0 | 7 | 0.0 | 35.6181 | 85.97 |
| 250 | 5.0 | 7.124 | 4.971 | 0 | 1 | 0.0 | 25.0155 | 30.22 |
| 500 | 1.0 | 6.867 | 1.0 | 0 | 6 | 0.0 | 30.542 | 85.44 |
| 500 | 5.0 | 6.867 | 4.979 | 0 | 1 | 0.0 | 25.3655 | 27.5 |
| 1000 | 1.0 | 5.549 | 0.995 | 0 | 5 | 0.0 | 25.8076 | 82.07 |
| 1000 | 5.0 | 5.549 | 4.949 | 0 | 1 | 0.0 | 25.0112 | 10.82 |

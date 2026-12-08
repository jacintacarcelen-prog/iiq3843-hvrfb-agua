## Tabla -- Agua por ciclo (régimen estable: ciclos 10-35)

`difusion_neta_por_ciclo_mL` y `arrastre_neto_por_ciclo_mL` usan la misma convención que `tabla_por_tramo`/Fig. 1 (promedio sobre las caras interiores, signo +x hacia el ánodo) -- NO son la descomposición exacta de `agua_por_ciclo_estable_mL` (que usa la cara 1 específica + corrección de la rebanada 0): son una vista complementaria para ver qué mecanismo domina.

`variacion_agua_por_ciclo_pct`: cambio porcentual, de punta a punta, entre el agua ganada POR EL CICLO 10 y el agua ganada POR EL CICLO 35 (cada uno es un número en mL/ciclo). NO es el aumento del volumen del tanque -- el tanque no cambia de volumen en este modelo (dV/dt=0, ver estrategias_agua.py); es solo cuánto se corre, ciclo a ciclo, la tasa de agua ganada por el catolito.

| J_Apm2 | agua_total_35ciclos_mL | agua_por_ciclo_estable_mL | variacion_agua_por_ciclo_pct | difusion_neta_por_ciclo_mL | arrastre_neto_por_ciclo_mL |
|---|---|---|---|---|---|
| 250 | 35.618 | 1.0237 | 3.38 | -1.035 | 0.0113 |
| 500 | 34.337 | 0.9864 | 3.16 | -1.0339 | 0.0474 |
| 1000 | 27.745 | 0.7914 | 1.24 | -0.9759 | 0.1844 |

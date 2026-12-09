# Caso base vs. caso nuevo

## Qué hace el script

`resultados_extra/P28_base_vs_nuevo.py`. NO simula nada: lee los .npz de 35 ciclos ya guardados y `resultados/tabla2_dia.csv`, e importa funciones ya existentes (`cargar_resultado`, `agua_por_ciclo_estable`). Compara el agua ganada por el catolito en el ciclo 1 (lo que da el código recibido, caso base) contra el régimen estable de 35 ciclos (caso nuevo), y agrega el agua/costo por día (solo disponible en el caso nuevo).

## Archivos de entrada (con fecha de modificación)

- `resultados/P28_n35_J250.npz`: modificado 2026-12-08 23:43:26
- `resultados/P28_n35_J500.npz`: modificado 2026-12-08 23:54:43
- `resultados/P28_n35_J1000.npz`: modificado 2026-12-09 00:11:15
- `resultados/tabla2_dia.csv` (leído, no recalculado)
- `resultados/tabla_agua_ciclo.csv` (leído solo para la verificación (c))

Los 3 `.npz` son posteriores a la corrección de `submesh.py` (commit `c2c8723`, 2026-12-08 23:30:29 -0300). Ninguno es anterior.

## Cómo reproducirlo

```
python resultados_extra/P28_base_vs_nuevo.py
```

## Números clave (sin interpretar)

```
J=250: ciclo1(base)=1.0001 mL, estable(nuevo)=1.0241 mL, diff_relativa=2.395%, cambio_vol_35c(nuevo)=7.1261%, agua_dia(nuevo)=9.216 mL, costo_dia(nuevo)=0.02048383 CLP
J=500: ciclo1(base)=0.9679 mL, estable(nuevo)=0.9878 mL, diff_relativa=2.058%, cambio_vol_35c(nuevo)=6.8771%, agua_dia(nuevo)=8.891 mL, costo_dia(nuevo)=0.01975957 CLP
J=1000: ciclo1(base)=0.8988 mL, estable(nuevo)=0.8003 mL, diff_relativa=-10.959%, cambio_vol_35c(nuevo)=5.6102%, agua_dia(nuevo)=7.203 mL, costo_dia(nuevo)=0.01600842 CLP

Verificación (b): ciclo1 J=500 = 0.9679 mL vs. guía 0.968 mL (diferencia 0.0001 mL)
Verificación (d): error de balance, J=1000 ciclo1 carga = 20.67 %
```

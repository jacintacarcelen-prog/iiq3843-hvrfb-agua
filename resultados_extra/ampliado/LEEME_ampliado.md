# Extras ampliados: tramos de 2 h y humedad del H2

## Qué hace cada archivo

- `P28_ampliado.py`: corre los dos extras. NO modifica ningún archivo existente; cambia T_TRAMO y la humedad del H2 pisando valores en memoria (ver docstring del script), siempre restaurándolos después de cada corrida.
- `P28_extraA_J{500,1000}_T7200.npz`: resultado crudo de ciclar() con tramos de 2 h (lo que devuelve ciclar, igual formato que resultados/P28_n35_J*.npz).
- `P28_extraB_J500_RH{080,050}.npz`: idem, con RH=0.8 y RH=0.5.
- `tabla_ampliado_largo.csv/.md`: Extra A, con diferencia relativa contra la referencia de 30 min (resultados/P28_n35_J*.npz, leída, no recalculada).
- `tabla_ampliado_humedad.csv/.md`: Extra B, con diferencia relativa contra RH=1 (resultados/P28_n35_J500.npz, leída, no recalculada).
- `P28_fig_extraA_largo.png`, `P28_fig_extraB_humedad.png`: una figura por extra.

## Comando exacto

```
python resultados_extra/ampliado/P28_ampliado.py --extra ambos
```
(también se puede `--extra A` o `--extra B` por separado)

## Cuánto tardó

- Extra A: 499.4 s (8.3 min) de corridas nuevas (no incluye lectura de .npz existentes, que es casi instantánea)
- Extra B: 597.3 s (10.0 min) de corridas nuevas (no incluye lectura de .npz existentes, que es casi instantánea)

## Qué NO es confiable o es hipótesis

- La estimación de tiempo mostrada en el chat antes de correr (~4-5x más lento por tramo de 2h) fue una extrapolación a partir de UN solo dato medido antes (3 ciclos de 30 min), no una medición directa de tramos de 2h. El tiempo real quedó anotado arriba.
- Con solo 6 ciclos (Extra A) o 12 ciclos (Extra B), la ventana de 'régimen estable' (últimos 3 ciclos) es una muestra más chica que la de las referencias de 35 ciclos (10-35, 26 ciclos). La columna `deriva_estable_pct` de cada tabla muestra la variación punta a punta dentro de esos 3 ciclos -- si es grande, esos 3 ciclos probablemente no alcanzaron a asentarse del todo.
- RH=0.8 y RH=0.5 (Extra B) están dentro del rango documentado como válido para la isoterma de sorción del modelo (0 <= actividad <= 1), pero no hay evidencia en el código de que el modelo haya sido calibrado o validado experimentalmente en ese extremo -- no verificable con lo que hay en el repo.
- `agua_neta_mL_hora` (Extra A) asume que tiene sentido normalizar linealmente por duración del tramo para comparar tramos de distinta duración; es solo una normalización aritmética, no algo verificado físicamente en este repo.
- El truco de pisar T_TRAMO / la humedad en memoria depende de que ciclar() y el residual del DAE los lean en cada llamada/paso (confirmado leyendo tutoriales/P28_ciclado.py y rfbmodel1D/cells/DAE/dae_residual_full_cell.py líneas 581-587), pero no se revisó línea por línea TODO el resto del paquete rfbmodel1D en busca de algún otro lugar que pudiera cachear ese valor por separado.

"""
P28_tablas.py
=============
Escribe tablas como .csv y .md en resultados/, a partir de resultados ya calculados o
de una corrida fresca y rápida de ciclar() (NUNCA de los 35 ciclos largos).

Tablas que escribe:
  tabla1_balance      : balance de agua de la membrana, por corriente, 35 ciclos
                        (lee resultados/P28_n35_J*.npz, NO simula)
  tabla_agua_ciclo     : agua por ciclo en régimen estable, 35 ciclos (ídem, NO simula)
  tabla_comparacion    : sin estrategia vs. con estrategia, 35 ciclos (ídem, NO simula)
  tabla2_dia           : agua y costo por día, 35 ciclos (ídem, NO simula)
  tabla1_por_tramo     : balance por tramo, 3 ciclos x 2 tramos x 3 corrientes = 18
                        filas (Paso 6 / Tabla 1). Esta SÍ corre ciclar(J, 3) fresco
                        (lo mismo que hace P28_ciclado.py), toma un par de minutos,
                        no lee ningún .npz.

Imprime en la terminal SOLO las rutas de los archivos que escribe.

No modifica rfbmodel1D, iiq3843_utils.py, ni P28_inicio.py.

Para reproducir exactamente lo mostrado en el chat:

    python tutoriales/P28_tablas.py --ciclos_por_dia 9 --precio_clp_m3 2222.52
"""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from estrategias_agua import aplicar_estrategia  # noqa: E402

from P28_paso8_estrategia import (  # noqa: E402
    cargar_resultado, CORRIENTES, N_CICLOS, CICLO_INICIO_ESTABLE,
)
from P28_ciclado import ciclar  # noqa: E402 -- solo para tabla1_por_tramo (3 ciclos, fresco)

SALIDA = RAIZ / "resultados"
V_W = 1.809e-5     # volumen molar del agua líquida [m3/mol]
V0 = 0.5e-3        # volumen del tanque de catolito [m3] (0.5 L)
THETAS = (0.01, 0.05)   # fijos: así los pide el Paso 4 de la guía, no son parámetro
N_CICLOS_TABLA1 = 3     # tabla1_por_tramo usa 3 ciclos (Paso 4/6), no 35 -- distinto de N_CICLOS


# ------------------------------------------------------------------------------
# Escritura genérica: una lista de dicts -> un .csv y un .md en resultados/
# ------------------------------------------------------------------------------

def escribir_tabla(filas, columnas, nombre, nota=""):
    """Escribe filas (lista de dicts, ya con los valores redondeados que se quieren
    mostrar) como resultados/<nombre>.csv y resultados/<nombre>.md. nota: texto libre
    que se antepone a la tabla markdown (supuestos, advertencias, etc.)."""
    ruta_csv = SALIDA / f"{nombre}.csv"
    ruta_md = SALIDA / f"{nombre}.md"

    with open(ruta_csv, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columnas)
        writer.writeheader()
        writer.writerows(filas)

    with open(ruta_md, "w") as fh:
        if nota:
            fh.write(nota.strip() + "\n\n")
        fh.write("| " + " | ".join(columnas) + " |\n")
        fh.write("|" + "|".join("---" for _ in columnas) + "|\n")
        for fila in filas:
            fh.write("| " + " | ".join(str(fila[c]) for c in columnas) + " |\n")

    return ruta_csv, ruta_md


def r(x, nd=4):
    """Redondea a nd decimales y devuelve float (evita -0.0 feo en el csv/md)."""
    v = round(float(x), nd)
    return 0.0 if v == 0 else v


# ------------------------------------------------------------------------------
# 1) tabla1_balance -- balance de agua de la membrana por tramo, resumido por corriente
# ------------------------------------------------------------------------------

def tabla1_balance(resultados):
    filas = []
    for J in CORRIENTES:
        res = resultados[J]
        err = res["error_balance"]
        diff_abs, flujo_bruto = res["balance_diff_abs"], res["balance_flujo_bruto"]
        with np.errstate(divide="ignore", invalid="ignore"):
            err_flujo = np.where(flujo_bruto > 1e-300, diff_abs / flujo_bruto * 100, np.nan)
        cat_final = res["agua_acumulada"][-1] * V_W * 1e6
        an_final = res["agua_anodo_acumulada"][-1] * V_W * 1e6
        filas.append({
            "J_Apm2": int(J),
            "n_tramos": int(err.size),
            "tramos_error_mayor_1pct": int(np.sum(err >= 1.0)),
            "error_balance_max_pct": r(err.max(), 2),
            "error_vs_flujo_bruto_max_pct": r(np.nanmax(err_flujo), 6),
            "catodo_mas_anodo_final_mL": r(cat_final + an_final, 4),
        })
    return filas


# ------------------------------------------------------------------------------
# 2) tabla_agua_ciclo -- agua total, agua/ciclo estable, deriva, aporte por mecanismo
# ------------------------------------------------------------------------------

def _agua_y_mecanismo_por_ciclo(res):
    """Devuelve (agua_por_ciclo[mL] para los N_CICLOS ciclos completos, dif_por_ciclo[mL],
    eod_por_ciclo[mL]), sumando los 2 tramos (carga+descarga) de cada ciclo."""
    A = float(res["area"])
    t, N_dif, N_eod = res["t"], res["N_dif_medio"], res["N_eod_medio"]
    fin_tramo = res["fin_tramo"]

    dif_por_ciclo, eod_por_ciclo = [], []
    inicio = 0
    for k, fin in enumerate(fin_tramo):
        sl = slice(inicio, fin + 1)
        dif_mL = np.trapezoid(N_dif[sl], t[sl]) * A * V_W * 1e6
        eod_mL = np.trapezoid(N_eod[sl], t[sl]) * A * V_W * 1e6
        if k % 2 == 0:          # carga: abre un ciclo nuevo
            dif_por_ciclo.append(dif_mL)
            eod_por_ciclo.append(eod_mL)
        else:                   # descarga: se suma al mismo ciclo
            dif_por_ciclo[-1] += dif_mL
            eod_por_ciclo[-1] += eod_mL
        inicio = fin + 1

    agua_ciclo = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6   # acumulado por ciclo
    agua_por_ciclo = np.diff(np.concatenate([[0.0], agua_ciclo]))      # agua EN cada ciclo
    return agua_por_ciclo, np.array(dif_por_ciclo), np.array(eod_por_ciclo)


def tabla_agua_ciclo(resultados):
    filas = []
    for J in CORRIENTES:
        res = resultados[J]
        agua_por_ciclo, dif_por_ciclo, eod_por_ciclo = _agua_y_mecanismo_por_ciclo(res)
        estable = agua_por_ciclo[CICLO_INICIO_ESTABLE - 1:]
        dif_estable = dif_por_ciclo[CICLO_INICIO_ESTABLE - 1:]
        eod_estable = eod_por_ciclo[CICLO_INICIO_ESTABLE - 1:]

        agua_total_mL = res["agua_acumulada"][res["fin_ciclo"][-1]] * V_W * 1e6
        deriva_pct = (estable[-1] - estable[0]) / estable[0] * 100

        filas.append({
            "J_Apm2": int(J),
            "agua_total_35ciclos_mL": r(agua_total_mL, 3),
            "agua_por_ciclo_estable_mL": r(estable.mean(), 4),
            "variacion_agua_por_ciclo_pct": r(deriva_pct, 2),
            "difusion_neta_por_ciclo_mL": r(dif_estable.mean(), 4),
            "arrastre_neto_por_ciclo_mL": r(eod_estable.mean(), 4),
        })
    return filas


# ------------------------------------------------------------------------------
# 3) tabla_comparacion -- sin estrategia vs. con estrategia, por corriente y theta
# ------------------------------------------------------------------------------

def tabla_comparacion(resultados):
    filas = []
    for J in CORRIENTES:
        res = resultados[J]
        t, agua = res["t"], res["agua_acumulada"]
        V_sin = V0 + V_W * agua                                   # sin estrategia: sin reponer nunca
        v_max_sin_pct = float(np.max(np.abs(V_sin - V0) / V0) * 100)

        for theta in THETAS:
            eventos, vol_total, V_con = aplicar_estrategia(t, agua, theta)
            v_max_con_pct = float(np.max(np.abs(V_con - V0) / V0) * 100)
            dif_relativa_pct = ((v_max_sin_pct - v_max_con_pct) / v_max_sin_pct * 100
                                 if v_max_sin_pct > 0 else float("nan"))
            filas.append({
                "J_Apm2": int(J),
                "theta_pct": r(theta * 100, 1),
                "V_max_pct_sin_estrategia": r(v_max_sin_pct, 3),
                "V_max_pct_con_estrategia": r(v_max_con_pct, 3),
                "correcciones_sin_estrategia": 0,
                "correcciones_con_estrategia": len(eventos),
                "volumen_movido_mL_sin_estrategia": 0.0,
                "volumen_movido_mL_con_estrategia": r(vol_total * 1e6, 4),
                "diferencia_relativa_pct": r(dif_relativa_pct, 2),
            })
    return filas


# ------------------------------------------------------------------------------
# 4) tabla2_dia -- agua y costo por día (Paso 8), ciclos_por_dia y precio son parámetros
# ------------------------------------------------------------------------------

def tabla2_dia(resultados, ciclos_por_dia_lista, precio_clp_m3_lista):
    filas = []
    for J in CORRIENTES:
        res = resultados[J]
        agua_por_ciclo, _, _ = _agua_y_mecanismo_por_ciclo(res)
        agua_ciclo_mL = agua_por_ciclo[CICLO_INICIO_ESTABLE - 1:].mean()
        A = float(res["area"])   # m2 (0.0025 para esta celda, ver "por m2" abajo)

        for theta in THETAS:
            for cpd in ciclos_por_dia_lista:
                agua_dia_mL_celda = agua_ciclo_mL * cpd
                agua_dia_L_celda = agua_dia_mL_celda / 1000.0   # usado abajo para el costo
                agua_dia_L_m2 = agua_dia_L_celda / A
                intervenciones_dia = agua_dia_mL_celda / (theta * V0 * 1e6)

                for precio in precio_clp_m3_lista:
                    costo_dia_celda = (agua_dia_L_celda / 1000.0) * precio
                    costo_dia_m2 = (agua_dia_L_m2 / 1000.0) * precio
                    filas.append({
                        "J_Apm2": int(J),
                        "theta_pct": r(theta * 100, 1),
                        "ciclos_por_dia": r(cpd, 2),
                        "precio_clp_m3": r(precio, 2),
                        "agua_dia_mL_por_celda": r(agua_dia_mL_celda, 3),
                        "agua_dia_L_por_m2": r(agua_dia_L_m2, 4),
                        "costo_clp_dia_por_celda": r(costo_dia_celda, 8),
                        "costo_clp_dia_por_m2": r(costo_dia_m2, 6),
                        "intervenciones_por_dia": r(intervenciones_dia, 3),
                    })
    return filas


# ------------------------------------------------------------------------------
# 5) tabla1_por_tramo -- balance por tramo, 3 ciclos x 2 tramos x 3 corrientes (Paso 6)
#    Única tabla que corre ciclar() fresco (3 ciclos, igual que P28_ciclado.py);
#    las otras 4 solo leen los .npz de 35 ciclos.
# ------------------------------------------------------------------------------

def tabla1_por_tramo(resultados_3ciclos):
    filas = []
    for J in CORRIENTES:
        res = resultados_3ciclos[J]
        t, N_dif, N_eod = res["t"], res["N_dif_medio"], res["N_eod_medio"]
        error_balance = res["error_balance"]
        diff_abs, flujo_bruto = res["balance_diff_abs"], res["balance_flujo_bruto"]
        A = float(res["area"])

        inicio = 0
        for k, fin in enumerate(res["fin_tramo"]):
            ciclo = k // 2 + 1
            tipo = "carga" if k % 2 == 0 else "descarga"
            sl = slice(inicio, fin + 1)
            dif_mL = np.trapezoid(N_dif[sl], t[sl]) * A * V_W * 1e6
            eod_mL = np.trapezoid(N_eod[sl], t[sl]) * A * V_W * 1e6
            fb = flujo_bruto[k]
            err_flujo = diff_abs[k] / fb * 100 if fb > 1e-300 else float("nan")
            mecanismo = "difusión" if abs(dif_mL) >= abs(eod_mL) else "arrastre"

            filas.append({
                "J_Apm2": int(J),
                "ciclo": ciclo,
                "tramo": tipo,
                "error_balance_pct": r(error_balance[k], 2),
                "error_vs_flujo_bruto_pct": r(err_flujo, 6),
                "difusion_integrada_mL": r(dif_mL, 4),
                "arrastre_integrado_mL": r(eod_mL, 4),
                "mecanismo_dominante": mecanismo,
            })
            inicio = fin + 1
    return filas


# ------------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                      formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ciclos_por_dia", type=float, nargs="+", required=True,
                         help="Lista de supuestos de ciclos de carga+descarga por día "
                              "(sin valor por defecto, ej: 9 13 24)")
    parser.add_argument("--precio_clp_m3", type=float, nargs="+", required=True,
                         help="Lista de precios del agua [CLP/m3] (sin valor por defecto, "
                              "ej: 2222.52)")
    args = parser.parse_args()

    resultados = {J: cargar_resultado(J) for J in CORRIENTES}

    rutas = []
    rutas.append(escribir_tabla(
        tabla1_balance(resultados),
        ["J_Apm2", "n_tramos", "tramos_error_mayor_1pct", "error_balance_max_pct",
         "error_vs_flujo_bruto_max_pct", "catodo_mas_anodo_final_mL"],
        "tabla1_balance",
        nota=(f"## Tabla 1 -- Balance de agua de la membrana ({N_CICLOS} ciclos, "
              f"2 tramos c/u = {N_CICLOS*2} tramos por corriente)\n\n"
              "`catodo_mas_anodo_final_mL`: agua acumulada en cátodo + ánodo al final de la "
              "corrida -- si la membrana no cambió su inventario neto de agua, debería ser "
              "chico frente a los totales individuales (~30 mL); es un chequeo de "
              "conservación, no un error.")))

    rutas.append(escribir_tabla(
        tabla_agua_ciclo(resultados),
        ["J_Apm2", "agua_total_35ciclos_mL", "agua_por_ciclo_estable_mL", "variacion_agua_por_ciclo_pct",
         "difusion_neta_por_ciclo_mL", "arrastre_neto_por_ciclo_mL"],
        "tabla_agua_ciclo",
        nota=(f"## Tabla -- Agua por ciclo (régimen estable: ciclos {CICLO_INICIO_ESTABLE}-{N_CICLOS})\n\n"
              "`difusion_neta_por_ciclo_mL` y `arrastre_neto_por_ciclo_mL` usan la misma "
              "convención que `tabla_por_tramo`/Fig. 1 (promedio sobre las caras interiores, "
              "signo +x hacia el ánodo) -- NO son la descomposición exacta de "
              "`agua_por_ciclo_estable_mL` (que usa la cara 1 específica + corrección de la "
              "rebanada 0): son una vista complementaria para ver qué mecanismo domina.\n\n"
              "`variacion_agua_por_ciclo_pct`: cambio porcentual, de punta a punta, entre el "
              "agua ganada POR EL CICLO 10 y el agua ganada POR EL CICLO 35 (cada uno es un "
              "número en mL/ciclo). NO es el aumento del volumen del tanque -- el tanque no "
              "cambia de volumen en este modelo (dV/dt=0, ver estrategias_agua.py); es solo "
              "cuánto se corre, ciclo a ciclo, la tasa de agua ganada por el catolito.")))

    rutas.append(escribir_tabla(
        tabla_comparacion(resultados),
        ["J_Apm2", "theta_pct", "V_max_pct_sin_estrategia", "V_max_pct_con_estrategia",
         "correcciones_sin_estrategia", "correcciones_con_estrategia",
         "volumen_movido_mL_sin_estrategia", "volumen_movido_mL_con_estrategia",
         "diferencia_relativa_pct"],
        "tabla_comparacion",
        nota=(f"## Tabla -- Sin estrategia vs. con estrategia ({N_CICLOS} ciclos)\n\n"
              "Nombres de columna descriptivos (`sin_estrategia`/`con_estrategia`): la "
              "definición formal de \"caso base\" y \"caso nuevo\" todavía no la confirma el "
              "profesor. `diferencia_relativa_pct` = cuánto reduce la estrategia el máximo "
              "desvío de V/V0 alcanzado.\n\n"
              "**Ojo al leer esta tabla:** con estrategia, `V_max_pct_con_estrategia` queda "
              "en ≈theta_pct **por construcción** (`aplicar_estrategia` repone apenas se "
              "cruza el umbral, así que el máximo que se alcanza a ver es, por diseño, "
              "cercano a theta). Por lo tanto `diferencia_relativa_pct` no es un resultado "
              "físico independiente del modelo -- es, en gran parte, una consecuencia directa "
              "de haber elegido ese theta, no un hallazgo sobre la estrategia en sí.")))

    rutas.append(escribir_tabla(
        tabla2_dia(resultados, args.ciclos_por_dia, args.precio_clp_m3),
        ["J_Apm2", "theta_pct", "ciclos_por_dia", "precio_clp_m3", "agua_dia_mL_por_celda",
         "agua_dia_L_por_m2", "costo_clp_dia_por_celda", "costo_clp_dia_por_m2",
         "intervenciones_por_dia"],
        "tabla2_dia",
        nota=(f"## Tabla 2 -- Agua repuesta por día y costo\n\n"
              f"Supuestos declarados en esta corrida: ciclos_por_dia = {args.ciclos_por_dia}; "
              f"precio_clp_m3 = {args.precio_clp_m3}. `agua_dia_*` NO depende de theta (la "
              "tasa de agua/ciclo es la misma); theta solo cambia `intervenciones_por_dia` "
              "(cada cuánto hay que intervenir). Por celda = área activa de la celda simulada "
              "(25 cm2); por m2 = normalizado por área de membrana.")))

    resultados_3c = {J: ciclar(J, N_CICLOS_TABLA1) for J in CORRIENTES}
    rutas.append(escribir_tabla(
        tabla1_por_tramo(resultados_3c),
        ["J_Apm2", "ciclo", "tramo", "error_balance_pct", "error_vs_flujo_bruto_pct",
         "difusion_integrada_mL", "arrastre_integrado_mL", "mecanismo_dominante"],
        "tabla1_por_tramo",
        nota=(f"## Tabla 1 -- Balance por tramo ({N_CICLOS_TABLA1} ciclos x 2 tramos x "
              f"{len(CORRIENTES)} corrientes = {N_CICLOS_TABLA1*2*len(CORRIENTES)} filas)\n\n"
              "Corrida fresca de `ciclar(J,3)` (misma que usa `P28_ciclado.py` para las "
              "Fig. 1 y 2), no viene de los .npz de 35 ciclos. `difusion_integrada_mL`/"
              "`arrastre_integrado_mL`: agua movida por cada mecanismo EN ESE TRAMO (signo "
              "+x hacia el ánodo). `mecanismo_dominante`: cuál de los dos es mayor en valor "
              "absoluto, en ese tramo puntual (no confundir con `mecanismo_dominante()` de "
              "P28_ciclado.py, que suma todos los tramos de un mismo tipo).")))

    for ruta_csv, ruta_md in rutas:
        print(ruta_csv)
        print(ruta_md)

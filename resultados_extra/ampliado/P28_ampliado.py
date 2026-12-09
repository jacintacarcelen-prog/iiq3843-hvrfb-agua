"""
P28_ampliado.py
================
Dos corridas extra, además de lo ya entregado (NO las reemplazan, NO cambian
nada de lo ya entregado):

Extra A: ciclos más largos (tramos de 2 h = 7200 s, en vez de 30 min = 1800 s),
         misma humedad del H2 (RH = 1, la actual), J = 500 y 1000 A/m2.
Extra B: efecto de la humedad del H2 del canal (RH = 0.8 y 0.5, contra la
         RH = 1 actual), tramos de 30 min (el caso nuevo normal), J = 500 A/m2.

Cómo se cambian los parámetros SIN editar ningún archivo del repo:
  - T_TRAMO: `P28_ciclado.py` lo lee como variable de módulo en cada llamada a
    ciclar() (tutoriales/P28_ciclado.py:24 y :90). Este script le pisa el
    atributo al módulo YA IMPORTADO en memoria (`P28_ciclado.T_TRAMO = ...`),
    corre, y lo deja como estaba. Cero bytes del archivo cambian.
  - Humedad del H2 (RH en el canal del ánodo): es el valor de
    bcs[Vars.a]["anode"]["right"] (rfbmodel1D/parameters/params.py:219). Ese
    diccionario (`bcs` = `SimulationParams.BCParams`) es el mismo objeto que
    usa la celda durante TODA la corrida (se lee en cada paso del solver, no
    solo al construir la celda: rfbmodel1D/cells/DAE/dae_residual_full_cell.py
    líneas 581-587). Por eso este script le pisa ese valor en memoria, llama a
    la ciclar() real sin tocarla, y lo restaura apenas termina esa corrida
    (try/finally, incluso si la corrida falla).

NO modifica, borra ni renombra ningún archivo existente del repo. NO hace
git add/commit/push. Solo crea archivos nuevos dentro de
resultados_extra/ampliado/. No re-simula lo ya entregado: las referencias de
30 min / RH=1 se leen de resultados/P28_n35_J*.npz (ya guardados).

No interpreta la física: solo imprime y guarda números y figuras.

Para reproducir:

    python resultados_extra/ampliado/P28_ampliado.py --extra A
    python resultados_extra/ampliado/P28_ampliado.py --extra B
    python resultados_extra/ampliado/P28_ampliado.py --extra ambos
"""
import argparse
import csv
import sys
import time
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent.parent
SALIDA = RAIZ / "resultados_extra" / "ampliado"
SALIDA.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(RAIZ / "tutoriales"))
sys.path.insert(0, str(RAIZ / "resultados_extra"))

import P28_ciclado  # noqa: E402 -- import del MÓDULO (no solo de ciclar), para poder pisar T_TRAMO
from P28_tablas import _agua_y_mecanismo_por_ciclo  # noqa: E402 -- ya existe, no se copia
from P28_paso8_estrategia import (  # noqa: E402
    cargar_resultado, agua_por_ciclo_estable, V_W, V0,
    N_CICLOS as N_CICLOS_REF, CICLO_INICIO_ESTABLE as CICLO_INICIO_ESTABLE_REF,
)
from P28_base_vs_nuevo import cambio_volumen_pct_35ciclos as cambio_volumen_pct  # noqa: E402

from rfbmodel1D.parameters.params import SimulationParams, Vars, boundary_condition  # noqa: E402

# ------------------------------------------------------------------------------
# Parámetros de este extra (ver plan acordado en el chat)
# ------------------------------------------------------------------------------
T_TRAMO_REF  = 1800.0   # 30 min, el caso nuevo normal (referencia)
T_TRAMO_LARGO = 7200.0  # 2 h

CORRIENTES_A = (500.0, 1000.0)
N_CICLOS_A = 6
CICLO_INICIO_ESTABLE_A = 4     # últimos 3 de 6: ciclos 4, 5, 6

J_B = 500.0
HUMEDADES_B = (0.8, 0.5)       # RH = 1 (actual) ya está en resultados/P28_n35_J500.npz
N_CICLOS_B = 12
CICLO_INICIO_ESTABLE_B = 10    # últimos 3 de 12: ciclos 10, 11, 12


def r(x, nd=4):
    v = round(float(x), nd)
    return 0.0 if v == 0 else v


# ------------------------------------------------------------------------------
# Corridas con parámetro pisado en memoria (ver docstring del archivo)
# ------------------------------------------------------------------------------

def correr_con_tramo(J, n, t_tramo):
    """Corre ciclar(J, n) real, pero con T_TRAMO = t_tramo en vez de 1800 s.
    No copia la función: la pisa y restaura en el módulo ya importado."""
    original = P28_ciclado.T_TRAMO
    P28_ciclado.T_TRAMO = t_tramo
    t0 = time.time()
    try:
        res = P28_ciclado.ciclar(J, n)
    finally:
        P28_ciclado.T_TRAMO = original
    return res, time.time() - t0


def correr_con_humedad(J, n, humedad):
    """Corre ciclar(J, n) real (T_TRAMO = 1800 s, el normal), pero con la BC de
    humedad del H2 del canal del ánodo pisada en memoria. No toca params.py."""
    original = SimulationParams.BCParams[Vars.a]["anode"]["right"]
    SimulationParams.BCParams[Vars.a]["anode"]["right"] = boundary_condition("dirichlet", humedad)
    t0 = time.time()
    try:
        res = P28_ciclado.ciclar(J, n)
    finally:
        SimulationParams.BCParams[Vars.a]["anode"]["right"] = original
    return res, time.time() - t0


def correr_con_intento(func, *args, **kwargs):
    """Envuelve una corrida: si falla, lo reporta tal cual (no la tapa ni la salta
    en silencio). Devuelve (res_o_None, dt, error_o_None)."""
    try:
        res, dt = func(*args, **kwargs)
        return res, dt, None
    except Exception as e:  # noqa: BLE001 -- se reporta explícitamente, no se traga
        return None, None, f"{type(e).__name__}: {e}"


# ------------------------------------------------------------------------------
# Métricas de régimen estable (mismas fórmulas que ya usa el proyecto)
# ------------------------------------------------------------------------------

def metricas_estable(res, ciclo_inicio, n_total, t_tramo):
    """Agua neta por difusión, por arrastre (EOD) y total [mL/ciclo] promediadas
    sobre los últimos ciclos (ciclo_inicio..n_total), cambio de volumen del
    catolito respecto de V0 al final de la corrida [%], peor error de balance
    de toda la corrida [%], deriva punta-a-punta dentro de la ventana estable
    [%], y agua neta por hora de operación [mL/h] (para comparar corridas con
    tramos de distinta duración en igualdad de condiciones)."""
    agua_por_ciclo, dif_por_ciclo, eod_por_ciclo = _agua_y_mecanismo_por_ciclo(res)
    sl = slice(ciclo_inicio - 1, n_total)
    estable, dif_estable, eod_estable = agua_por_ciclo[sl], dif_por_ciclo[sl], eod_por_ciclo[sl]
    deriva = (estable[-1] - estable[0]) / estable[0] * 100 if estable[0] != 0 else float("nan")
    horas_por_ciclo = 2 * t_tramo / 3600.0   # carga + descarga
    return {
        "dif_mL": dif_estable.mean(),
        "eod_mL": eod_estable.mean(),
        "neta_mL": estable.mean(),
        "neta_mL_hora": estable.mean() / horas_por_ciclo,
        "cambio_vol_pct": cambio_volumen_pct(res),
        "error_balance_max_pct": float(res["error_balance"].max()),
        "deriva_estable_pct": deriva,
    }


def metricas_referencia(J, t_tramo=T_TRAMO_REF):
    """Mismas métricas, pero sobre resultados/P28_n35_J*.npz (35 ciclos, RH=1,
    30 min por tramo), ya guardados -- NO se re-simula."""
    res = cargar_resultado(J)
    return metricas_estable(res, CICLO_INICIO_ESTABLE_REF, N_CICLOS_REF, t_tramo), res


def diff_rel(largo, ref):
    if ref == 0 or (isinstance(ref, float) and np.isnan(ref)):
        return float("nan")
    return (largo - ref) / ref * 100


def escribir_tabla(filas, columnas, nombre, nota=""):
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


# ------------------------------------------------------------------------------
# Extra A: tramos de 2 h
# ------------------------------------------------------------------------------

def correr_extra_a():
    print("=== Extra A: tramos de 2 h (7200 s) ===\n")
    filas = []
    tiempos = {}
    for J in CORRIENTES_A:
        print(f"Corriendo J={J:.0f} A/m2, {N_CICLOS_A} ciclos, tramos de 2 h...")
        res, dt, err = correr_con_intento(correr_con_tramo, J, N_CICLOS_A, T_TRAMO_LARGO)
        if err is not None:
            print(f"  FALLÓ: {err}")
            filas.append({"J_Apm2": int(J), "caso": "2h", "estado": f"FALLÓ: {err}"})
            continue
        print(f"  tardó {dt:.1f} s")
        tiempos[J] = dt
        np.savez_compressed(SALIDA / f"P28_extraA_J{J:.0f}_T7200.npz", **res)

        m_largo = metricas_estable(res, CICLO_INICIO_ESTABLE_A, N_CICLOS_A, T_TRAMO_LARGO)
        m_ref, res_ref = metricas_referencia(J, T_TRAMO_REF)  # lee resultados/P28_n35_J*.npz, NO recalcula

        for caso, m, tramo in (("2h", m_largo, T_TRAMO_LARGO), ("30min_referencia", m_ref, T_TRAMO_REF)):
            es_ref = caso == "30min_referencia"
            filas.append({
                "J_Apm2": int(J),
                "caso": caso,
                "tramo_s": tramo,
                "difusion_neta_mL_ciclo": r(m["dif_mL"]),
                "arrastre_neto_mL_ciclo": r(m["eod_mL"]),
                "agua_neta_mL_ciclo": r(m["neta_mL"]),
                "agua_neta_mL_hora": r(m["neta_mL_hora"]),
                "cambio_volumen_pct_final": r(m["cambio_vol_pct"]),
                "error_balance_max_pct": r(m["error_balance_max_pct"], 2),
                "deriva_estable_pct": r(m["deriva_estable_pct"], 2),
                "diff_rel_difusion_pct": 0.0 if es_ref else r(diff_rel(m["dif_mL"], m_ref["dif_mL"]), 2),
                "diff_rel_arrastre_pct": 0.0 if es_ref else r(diff_rel(m["eod_mL"], m_ref["eod_mL"]), 2),
                "diff_rel_agua_neta_ciclo_pct": 0.0 if es_ref else r(diff_rel(m["neta_mL"], m_ref["neta_mL"]), 2),
                "diff_rel_agua_neta_hora_pct": 0.0 if es_ref else r(diff_rel(m["neta_mL_hora"], m_ref["neta_mL_hora"]), 2),
            })

    columnas = ["J_Apm2", "caso", "tramo_s", "difusion_neta_mL_ciclo", "arrastre_neto_mL_ciclo",
                "agua_neta_mL_ciclo", "agua_neta_mL_hora", "cambio_volumen_pct_final",
                "error_balance_max_pct", "deriva_estable_pct", "diff_rel_difusion_pct",
                "diff_rel_arrastre_pct", "diff_rel_agua_neta_ciclo_pct", "diff_rel_agua_neta_hora_pct"]
    nota = (
        "## Extra A: tramos de 2 h vs. 30 min\n\n"
        f"Caso '2h': {N_CICLOS_A} ciclos nuevos, tramos de 7200 s, régimen estable = "
        f"últimos 3 ciclos ({CICLO_INICIO_ESTABLE_A}-{N_CICLOS_A}). "
        f"Caso '30min_referencia': leído de resultados/P28_n35_J*.npz (ya existente, NO se "
        f"recalculó), {N_CICLOS_REF} ciclos, régimen estable = ciclos "
        f"{CICLO_INICIO_ESTABLE_REF}-{N_CICLOS_REF} (26 ciclos -- ventana más grande que la "
        "del caso '2h' porque esa corrida ya estaba hecha con más ciclos).\n\n"
        "`diff_rel_*_pct` = (2h - 30min_referencia) / 30min_referencia * 100.\n\n"
        "`agua_neta_mL_ciclo` y sus diff_rel NO son en igualdad de condiciones (un ciclo "
        "de 2h dura 4x un ciclo de 30 min). `agua_neta_mL_hora` SÍ normaliza por duración "
        "del ciclo (mL ganados por el catolito por cada hora de operación, carga+descarga) "
        "y es la comparación en igualdad de condiciones que se pidió.\n\n"
        "`deriva_estable_pct`: variación punta a punta DENTRO de la ventana de 3 ciclos "
        "usada como 'estable' -- con solo 3 ciclos es una muestra chica; si es grande, "
        "significa que esos 3 ciclos probablemente no alcanzaron a asentarse del todo."
    )
    ruta_csv, ruta_md = escribir_tabla(filas, columnas, "tabla_ampliado_largo", nota=nota)
    return filas, ruta_csv, ruta_md, tiempos


# ------------------------------------------------------------------------------
# Extra B: humedad del H2
# ------------------------------------------------------------------------------

def correr_extra_b():
    print("=== Extra B: humedad del H2 del canal (RH) ===\n")
    filas = []
    tiempos = {}

    m_ref, res_ref = metricas_referencia(J_B, T_TRAMO_REF)
    filas.append({
        "J_Apm2": int(J_B), "humedad_RH": 1.0, "caso": "RH=1 (referencia, ya existente)",
        "difusion_neta_mL_ciclo": r(m_ref["dif_mL"]), "arrastre_neto_mL_ciclo": r(m_ref["eod_mL"]),
        "agua_neta_mL_ciclo": r(m_ref["neta_mL"]), "cambio_volumen_pct_final": r(m_ref["cambio_vol_pct"]),
        "error_balance_max_pct": r(m_ref["error_balance_max_pct"], 2),
        "deriva_estable_pct": r(m_ref["deriva_estable_pct"], 2),
        "diff_rel_difusion_pct": 0.0, "diff_rel_arrastre_pct": 0.0,
        "diff_rel_agua_neta_pct": 0.0, "diff_rel_cambio_volumen_pct": 0.0,
    })

    for humedad in HUMEDADES_B:
        print(f"Corriendo J={J_B:.0f} A/m2, RH={humedad}, {N_CICLOS_B} ciclos, tramos de 30 min...")
        res, dt, err = correr_con_intento(correr_con_humedad, J_B, N_CICLOS_B, humedad)
        if err is not None:
            print(f"  FALLÓ: {err}")
            filas.append({"J_Apm2": int(J_B), "humedad_RH": humedad, "caso": f"FALLÓ: {err}"})
            continue
        print(f"  tardó {dt:.1f} s")
        tiempos[humedad] = dt
        etiqueta_rh = f"{humedad:.2f}".replace(".", "")   # 0.8 -> "080", 0.5 -> "050"
        np.savez_compressed(SALIDA / f"P28_extraB_J500_RH{etiqueta_rh}.npz", **res)

        m = metricas_estable(res, CICLO_INICIO_ESTABLE_B, N_CICLOS_B, T_TRAMO_REF)
        filas.append({
            "J_Apm2": int(J_B), "humedad_RH": humedad, "caso": f"RH={humedad}",
            "difusion_neta_mL_ciclo": r(m["dif_mL"]), "arrastre_neto_mL_ciclo": r(m["eod_mL"]),
            "agua_neta_mL_ciclo": r(m["neta_mL"]), "cambio_volumen_pct_final": r(m["cambio_vol_pct"]),
            "error_balance_max_pct": r(m["error_balance_max_pct"], 2),
            "deriva_estable_pct": r(m["deriva_estable_pct"], 2),
            "diff_rel_difusion_pct": r(diff_rel(m["dif_mL"], m_ref["dif_mL"]), 2),
            "diff_rel_arrastre_pct": r(diff_rel(m["eod_mL"], m_ref["eod_mL"]), 2),
            "diff_rel_agua_neta_pct": r(diff_rel(m["neta_mL"], m_ref["neta_mL"]), 2),
            "diff_rel_cambio_volumen_pct": r(diff_rel(m["cambio_vol_pct"], m_ref["cambio_vol_pct"]), 2),
        })

    columnas = ["J_Apm2", "humedad_RH", "caso", "difusion_neta_mL_ciclo", "arrastre_neto_mL_ciclo",
                "agua_neta_mL_ciclo", "cambio_volumen_pct_final", "error_balance_max_pct",
                "deriva_estable_pct", "diff_rel_difusion_pct", "diff_rel_arrastre_pct",
                "diff_rel_agua_neta_pct", "diff_rel_cambio_volumen_pct"]
    nota = (
        "## Extra B: humedad del H2 del canal (RH)\n\n"
        f"J = {J_B:.0f} A/m2, tramos de 30 min (igual que el caso nuevo normal) en los "
        f"{N_CICLOS_B} ciclos nuevos; régimen estable = últimos 3 ciclos "
        f"({CICLO_INICIO_ESTABLE_B}-{N_CICLOS_B}). Fila 'RH=1': leída de "
        f"resultados/P28_n35_J500.npz (ya existente, NO se recalculó), régimen estable = "
        f"ciclos {CICLO_INICIO_ESTABLE_REF}-{N_CICLOS_REF} (26 ciclos -- ventana distinta a "
        "la de las filas RH=0.8/0.5, que solo tienen 12 ciclos corridos).\n\n"
        "`diff_rel_*_pct` = (RH=0.8 o 0.5 - RH=1) / RH=1 * 100. Acá SÍ es en igualdad de "
        "condiciones (mismos 30 min por tramo en las 3 filas), por eso no se agrega columna "
        "'por hora'.\n\n"
        "RH=0.8 y RH=0.5 están dentro del rango documentado como válido para la isoterma de "
        "sorción del modelo (0 <= actividad <= 1, rfbmodel1D/cells/methods/"
        "return_lambda_eq.py:71,75); no hay evidencia en el código de que haya sido "
        "calibrada/validada experimentalmente en ese extremo -- eso es 'no verificable' con "
        "lo que hay en el repo."
    )
    ruta_csv, ruta_md = escribir_tabla(filas, columnas, "tabla_ampliado_humedad", nota=nota)
    return filas, ruta_csv, ruta_md, tiempos


# ------------------------------------------------------------------------------
# Figuras
# ------------------------------------------------------------------------------

def figura_extra_a(filas_validas_por_J):
    fig, axes = plt.subplots(1, len(filas_validas_por_J), figsize=(6 * len(filas_validas_por_J), 4.5),
                              sharey=False)
    if len(filas_validas_por_J) == 1:
        axes = [axes]
    for ax, (J, (res_largo, res_ref)) in zip(axes, filas_validas_por_J.items()):
        agua_largo = res_largo["agua_acumulada"][res_largo["fin_ciclo"]] * V_W * 1e6
        por_ciclo_largo = np.diff(np.concatenate([[0.0], agua_largo]))
        agua_ref = res_ref["agua_acumulada"][res_ref["fin_ciclo"]] * V_W * 1e6
        por_ciclo_ref = np.diff(np.concatenate([[0.0], agua_ref]))[:N_CICLOS_A]

        ciclos = np.arange(1, N_CICLOS_A + 1)
        ax.plot(ciclos, por_ciclo_largo, marker="o", color="tab:purple", label="tramos 2 h")
        ax.plot(ciclos, por_ciclo_ref, marker="s", color="tab:gray", linestyle="--",
                label="tramos 30 min (referencia, primeros ciclos)")
        ax.axvspan(CICLO_INICIO_ESTABLE_A, N_CICLOS_A, color="tab:purple", alpha=0.12)
        ax.set_xlabel("número de ciclo")
        ax.set_ylabel("agua ganada por el catolito [mL/ciclo]")
        ax.set_title(f"J = {J:.0f} A/m2")
        ax.set_xticks(ciclos)
        ax.legend(fontsize=8)
    fig.suptitle("Extra A -- agua por ciclo: tramos de 2 h vs. 30 min (sombreado = régimen estable, 2h)")
    fig.tight_layout()
    ruta = SALIDA / "P28_fig_extraA_largo.png"
    fig.savefig(ruta, dpi=200, bbox_inches="tight")
    return ruta


def figura_extra_b(res_por_humedad, res_ref):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    agua_ref = res_ref["agua_acumulada"][res_ref["fin_ciclo"]] * V_W * 1e6
    por_ciclo_ref = np.diff(np.concatenate([[0.0], agua_ref]))[:N_CICLOS_B]
    ciclos = np.arange(1, N_CICLOS_B + 1)
    ax.plot(ciclos, por_ciclo_ref, marker="s", color="black", label="RH = 1 (referencia)")
    colores = {0.8: "tab:blue", 0.5: "tab:orange"}
    for humedad, res in res_por_humedad.items():
        agua = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6
        por_ciclo = np.diff(np.concatenate([[0.0], agua]))
        ax.plot(ciclos, por_ciclo, marker="o", color=colores.get(humedad, "tab:green"),
                label=f"RH = {humedad}")
    ax.axvspan(CICLO_INICIO_ESTABLE_B, N_CICLOS_B, color="tab:gray", alpha=0.15, label="régimen estable")
    ax.set_xlabel("número de ciclo")
    ax.set_ylabel("agua ganada por el catolito [mL/ciclo]")
    ax.set_title(f"Extra B -- agua por ciclo, J = {J_B:.0f} A/m2, tramos de 30 min")
    ax.set_xticks(ciclos)
    ax.legend(fontsize=8)
    fig.tight_layout()
    ruta = SALIDA / "P28_fig_extraB_humedad.png"
    fig.savefig(ruta, dpi=200, bbox_inches="tight")
    return ruta


# ------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--extra", choices=["A", "B", "ambos"], required=True,
                        help="qué extra correr: A (tramos de 2h), B (humedad), o ambos")
    args = parser.parse_args()

    archivos_generados = []
    tiempos_todo = {}
    tabla_a = tabla_b = None
    res_a_para_figura = {}
    res_b_para_figura = {}

    if args.extra in ("A", "ambos"):
        tabla_a, csv_a, md_a, tiempos_a = correr_extra_a()
        archivos_generados += [csv_a, md_a]
        tiempos_todo["Extra A"] = sum(tiempos_a.values())
        for J in CORRIENTES_A:
            archivo_largo = SALIDA / f"P28_extraA_J{J:.0f}_T7200.npz"
            if archivo_largo.exists():
                with np.load(archivo_largo) as d:
                    res_largo = {k: d[k] for k in d.files}
                res_ref = cargar_resultado(J)
                res_a_para_figura[J] = (res_largo, res_ref)
        if res_a_para_figura:
            ruta_fig_a = figura_extra_a(res_a_para_figura)
            archivos_generados.append(ruta_fig_a)

    if args.extra in ("B", "ambos"):
        tabla_b, csv_b, md_b, tiempos_b = correr_extra_b()
        archivos_generados += [csv_b, md_b]
        tiempos_todo["Extra B"] = sum(tiempos_b.values())
        res_ref_b = cargar_resultado(J_B)
        for humedad in HUMEDADES_B:
            etiqueta_rh = f"{humedad:.2f}".replace(".", "")
            archivo = SALIDA / f"P28_extraB_J500_RH{etiqueta_rh}.npz"
            if archivo.exists():
                with np.load(archivo) as d:
                    res_b_para_figura[humedad] = {k: d[k] for k in d.files}
        if res_b_para_figura:
            ruta_fig_b = figura_extra_b(res_b_para_figura, res_ref_b)
            archivos_generados.append(ruta_fig_b)

    # --- LEEME_ampliado.md ----------------------------------------------------
    with open(SALIDA / "LEEME_ampliado.md", "w") as fh:
        fh.write("# Extras ampliados: tramos de 2 h y humedad del H2\n\n")
        fh.write("## Qué hace cada archivo\n\n")
        fh.write("- `P28_ampliado.py`: corre los dos extras. NO modifica ningún archivo "
                 "existente; cambia T_TRAMO y la humedad del H2 pisando valores en memoria "
                 "(ver docstring del script), siempre restaurándolos después de cada corrida.\n")
        fh.write("- `P28_extraA_J{500,1000}_T7200.npz`: resultado crudo de ciclar() con "
                 "tramos de 2 h (lo que devuelve ciclar, igual formato que "
                 "resultados/P28_n35_J*.npz).\n")
        fh.write("- `P28_extraB_J500_RH{080,050}.npz`: idem, con RH=0.8 y RH=0.5.\n")
        fh.write("- `tabla_ampliado_largo.csv/.md`: Extra A, con diferencia relativa contra "
                 "la referencia de 30 min (resultados/P28_n35_J*.npz, leída, no recalculada).\n")
        fh.write("- `tabla_ampliado_humedad.csv/.md`: Extra B, con diferencia relativa contra "
                 "RH=1 (resultados/P28_n35_J500.npz, leída, no recalculada).\n")
        fh.write("- `P28_fig_extraA_largo.png`, `P28_fig_extraB_humedad.png`: una figura por "
                 "extra.\n\n")
        fh.write("## Comando exacto\n\n```\npython resultados_extra/ampliado/P28_ampliado.py --extra ambos\n```\n")
        fh.write("(también se puede `--extra A` o `--extra B` por separado)\n\n")
        fh.write("## Cuánto tardó\n\n")
        for nombre, dt in tiempos_todo.items():
            fh.write(f"- {nombre}: {dt:.1f} s ({dt/60:.1f} min) de corridas nuevas (no incluye "
                     f"lectura de .npz existentes, que es casi instantánea)\n")
        fh.write("\n## Qué NO es confiable o es hipótesis\n\n")
        fh.write("- La estimación de tiempo mostrada en el chat antes de correr (~4-5x más "
                 "lento por tramo de 2h) fue una extrapolación a partir de UN solo dato "
                 "medido antes (3 ciclos de 30 min), no una medición directa de tramos de 2h. "
                 "El tiempo real quedó anotado arriba.\n")
        fh.write("- Con solo 6 ciclos (Extra A) o 12 ciclos (Extra B), la ventana de 'régimen "
                 "estable' (últimos 3 ciclos) es una muestra más chica que la de las "
                 f"referencias de 35 ciclos ({CICLO_INICIO_ESTABLE_REF}-{N_CICLOS_REF}, 26 "
                 "ciclos). La columna `deriva_estable_pct` de cada tabla muestra la variación "
                 "punta a punta dentro de esos 3 ciclos -- si es grande, esos 3 ciclos "
                 "probablemente no alcanzaron a asentarse del todo.\n")
        fh.write("- RH=0.8 y RH=0.5 (Extra B) están dentro del rango documentado como válido "
                 "para la isoterma de sorción del modelo (0 <= actividad <= 1), pero no hay "
                 "evidencia en el código de que el modelo haya sido calibrado o validado "
                 "experimentalmente en ese extremo -- no verificable con lo que hay en el "
                 "repo.\n")
        fh.write("- `agua_neta_mL_hora` (Extra A) asume que tiene sentido normalizar linealmente "
                 "por duración del tramo para comparar tramos de distinta duración; es solo "
                 "una normalización aritmética, no algo verificado físicamente en este "
                 "repo.\n")
        fh.write("- El truco de pisar T_TRAMO / la humedad en memoria depende de que ciclar() "
                 "y el residual del DAE los lean en cada llamada/paso (confirmado leyendo "
                 "tutoriales/P28_ciclado.py y rfbmodel1D/cells/DAE/dae_residual_full_cell.py "
                 "líneas 581-587), pero no se revisó línea por línea TODO el resto del "
                 "paquete rfbmodel1D en busca de algún otro lugar que pudiera cachear ese "
                 "valor por separado.\n")

    archivos_generados.append(SALIDA / "LEEME_ampliado.md")
    print("\nArchivos escritos en resultados_extra/ampliado/:")
    for ruta in archivos_generados:
        print(f"  {ruta}")

    if tabla_a:
        print("\n--- tabla_ampliado_largo ---")
        for fila in tabla_a:
            print(fila)
    if tabla_b:
        print("\n--- tabla_ampliado_humedad ---")
        for fila in tabla_b:
            print(fila)

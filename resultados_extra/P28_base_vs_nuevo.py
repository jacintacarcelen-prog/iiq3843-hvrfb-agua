"""
P28_base_vs_nuevo.py
======================
CASO BASE vs. CASO NUEVO (rúbrica: comparación cuantitativa + diferencias
relativas). Solo entrega números y figuras -- no interpreta nada.

CASO BASE = el código recibido tal cual (rfbmodel1D + tutoriales/P28_inicio.py):
  simula UN ciclo de carga y descarga; el volumen del tanque es constante POR
  CONSTRUCCIÓN del modelo (tank_residual, rfbmodel1D/cells/DAE/
  dae_residual_full_cell.py:325: `res_view[:,4] = yp_tank[4]`, fuerza dV/dt=0);
  no tiene reposición por umbral ni calcula agua/costo por día.
CASO NUEVO = lo agregado: `ciclar(J,35)` (tutoriales/P28_ciclado.py) encadena 35
  ciclos y entrega el agua acumulada como curva continua; `aplicar_estrategia`
  (src/estrategias_agua.py) aplica la reposición por umbral; `tabla2_dia`
  (tutoriales/P28_tablas.py) calcula agua y costo por día.

NO vuelve a simular nada: lee resultados/P28_n35_J{250,500,1000}.npz y
resultados/tabla2_dia.csv ya guardados. Importa (no copia ni edita):
  tutoriales/P28_paso8_estrategia.py: cargar_resultado, agua_por_ciclo_estable,
  CORRIENTES, N_CICLOS, CICLO_INICIO_ESTABLE, V_W, V0.

No modifica, borra ni renombra ningún archivo existente del repo. Solo crea
archivos nuevos dentro de resultados_extra/.

Para reproducir:

    python resultados_extra/P28_base_vs_nuevo.py
"""
import csv
import sys
import datetime
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "resultados_extra"
RESULTADOS = RAIZ / "resultados"

sys.path.insert(0, str(RAIZ / "tutoriales"))
from P28_paso8_estrategia import (  # noqa: E402
    cargar_resultado, agua_por_ciclo_estable, CORRIENTES, N_CICLOS,
    CICLO_INICIO_ESTABLE, V_W, V0,
)

FECHA_FIX_SUBMESH = "2026-12-08 23:30:29 -0300"   # commit c2c8723
AGUA_968_GUIA = 0.968   # valor de referencia de la guía (1 ciclo, J=500)


def r(x, nd=4):
    v = round(float(x), nd)
    return 0.0 if v == 0 else v


# ------------------------------------------------------------------------------
# (a) Verificación: fecha de los .npz vs. corrección de submesh.py
# ------------------------------------------------------------------------------

def verificar_fechas_npz():
    fix_ts = datetime.datetime.strptime(FECHA_FIX_SUBMESH, "%Y-%m-%d %H:%M:%S %z").timestamp()
    print(f"Corrección de submesh.py (commit c2c8723): {FECHA_FIX_SUBMESH}\n")
    mtimes = {}
    hay_viejos = False
    for J in CORRIENTES:
        archivo = RESULTADOS / f"P28_n{N_CICLOS}_J{J:.0f}.npz"
        mtime = archivo.stat().st_mtime
        mtimes[J] = datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
        mas_viejo = mtime < fix_ts
        hay_viejos |= mas_viejo
        etiqueta = "MÁS ANTIGUO QUE EL FIX -- revisar" if mas_viejo else "posterior al fix, OK"
        print(f"  {archivo.name}: modificado {mtimes[J]}  ->  {etiqueta}")
    print()
    return mtimes, (not hay_viejos)


# ------------------------------------------------------------------------------
# Cálculos (todo fresco a partir de los .npz)
# ------------------------------------------------------------------------------

def agua_ciclo1_mL(res):
    """Agua ganada por el catolito al final del ciclo 1 [mL] -- mismo método que
    P28_inicio.py y que agua_acumulada en ciclar(): cara interior 1 + corrección
    de inventario de la rebanada 0, integrado con los pasos propios del solver."""
    idx_fin_ciclo1 = res["fin_ciclo"][0]
    return res["agua_acumulada"][idx_fin_ciclo1] * V_W * 1e6


def agua_por_ciclo_array_mL(res):
    """Agua ganada POR CADA uno de los 35 ciclos [mL] (un valor por ciclo, para
    la figura). Misma fórmula que agua_por_ciclo_estable (P28_paso8_estrategia.py)."""
    agua_ciclo = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6
    return np.diff(np.concatenate([[0.0], agua_ciclo]))


def cambio_volumen_pct_35ciclos(res):
    """(V-V0)/V0*100 al final del ciclo 35, SIN aplicar ninguna reposición
    (V = V0 + V_W*agua_acumulada, directo -- "sin intervención")."""
    V_final = V0 + V_W * res["agua_acumulada"][-1]
    return (V_final - V0) / V0 * 100


def leer_tabla2_dia():
    """Lee resultados/tabla2_dia.csv (ya existente, NO se recalcula). agua_dia_*
    no depende de theta (ver nota de esa tabla); se usa la fila theta=1%."""
    archivo = RESULTADOS / "tabla2_dia.csv"
    datos = {}
    with open(archivo, newline="") as fh:
        for row in csv.DictReader(fh):
            if float(row["theta_pct"]) == 1.0:
                datos[int(float(row["J_Apm2"]))] = row
    return datos, archivo


# ------------------------------------------------------------------------------
# Escritura de tabla (estilo igual al de los otros scripts de resultados_extra/)
# ------------------------------------------------------------------------------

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


if __name__ == "__main__":
    mtimes, ok_fechas = verificar_fechas_npz()

    resultados = {J: cargar_resultado(J) for J in CORRIENTES}
    tabla2_dia, archivo_tabla2 = leer_tabla2_dia()

    # --- Verificación (d): el tramo de 20.67% esta en el ciclo 1 de J=1000? ----
    err_j1000 = resultados[1000.0]["error_balance"]
    err_ciclo1_carga = err_j1000[0]
    print(f"Verificación (d): J=1000, ciclo 1, carga -- error de balance = "
          f"{err_ciclo1_carga:.2f} %")
    afecta_ciclo1 = err_ciclo1_carga >= 1.0
    if afecta_ciclo1:
        print("  -> SÍ: el ciclo 1 de J=1000 incluye ese tramo. Afecta SOLO al chequeo de "
              "balance de ese tramo (ΔW≈0 ahí, ver auditorías anteriores); NO invalida el "
              "número de agua_ciclo1_mL en sí, que es una integral bien definida -- pero "
              "se deja declarado para que no sea una sorpresa al leer la fila de 1000 A/m2.\n")
    else:
        print("  -> NO.\n")

    # --- Construcción de la tabla principal -------------------------------------
    filas = []
    for J in CORRIENTES:
        res = resultados[J]
        ciclo1 = agua_ciclo1_mL(res)
        estable, _ = agua_por_ciclo_estable(res)
        diff_rel = (estable - ciclo1) / ciclo1 * 100
        cambio_vol_nuevo = cambio_volumen_pct_35ciclos(res)
        fila_t2 = tabla2_dia.get(int(J))

        filas.append({
            "J_Apm2": int(J),
            "agua_ciclo1_mL_caso_base": r(ciclo1, 4),
            "agua_ciclo_estable_mL_caso_nuevo": r(estable, 4),
            "diferencia_relativa_pct": r(diff_rel, 3),
            "cambio_volumen_35ciclos_pct_caso_base": 0.0,
            "cambio_volumen_35ciclos_pct_caso_nuevo": r(cambio_vol_nuevo, 4),
            "agua_dia_mL_celda_caso_base": "no disponible",
            "costo_clp_dia_celda_caso_base": "no disponible",
            "agua_dia_mL_celda_caso_nuevo": fila_t2["agua_dia_mL_por_celda"] if fila_t2 else "N/A",
            "costo_clp_dia_celda_caso_nuevo": fila_t2["costo_clp_dia_por_celda"] if fila_t2 else "N/A",
        })

    columnas = ["J_Apm2", "agua_ciclo1_mL_caso_base", "agua_ciclo_estable_mL_caso_nuevo",
                "diferencia_relativa_pct", "cambio_volumen_35ciclos_pct_caso_base",
                "cambio_volumen_35ciclos_pct_caso_nuevo", "agua_dia_mL_celda_caso_base",
                "costo_clp_dia_celda_caso_base", "agua_dia_mL_celda_caso_nuevo",
                "costo_clp_dia_celda_caso_nuevo"]

    nota = (
        "## Caso base (código recibido) vs. caso nuevo (lo agregado)\n\n"
        "CASO BASE = `P28_inicio.py` + `rfbmodel1D` tal cual se recibieron: 1 ciclo, "
        "volumen del tanque constante POR CONSTRUCCIÓN del modelo (`tank_residual`, "
        "`dae_residual_full_cell.py:325`, `res_view[:,4]=yp_tank[4]` fuerza dV/dt=0 -- "
        "por eso `cambio_volumen_35ciclos_pct_caso_base` es 0% por definición, no un "
        "resultado medido). CASO NUEVO = `ciclar(J,35)` + `aplicar_estrategia` + Tabla 2.\n\n"
        "`agua_ciclo1_mL_caso_base`: agua ganada por el catolito al final del ciclo 1 "
        "(cara interior 1 + corrección de inventario, igual método que `P28_inicio.py`).\n\n"
        "`agua_ciclo_estable_mL_caso_nuevo`: misma convención que "
        "`resultados/tabla_agua_ciclo.csv` (columna `agua_por_ciclo_estable_mL`): "
        "promedio del agua ganada POR CADA ciclo, en los ciclos "
        f"{CICLO_INICIO_ESTABLE} a {N_CICLOS}.\n\n"
        "`diferencia_relativa_pct` = (estable - ciclo1) / ciclo1 * 100.\n\n"
        f"`agua_dia_*_caso_nuevo` y `costo_clp_dia_*_caso_nuevo`: leídos de "
        f"`{archivo_tabla2.relative_to(RAIZ)}` (fila theta=1%, no se recalculan aquí; "
        "`agua_dia_*` no depende de theta, ver esa tabla)."
    )
    ruta_csv1, ruta_md1 = escribir_tabla(filas, columnas, "tabla_base_vs_nuevo", nota=nota)

    # --- Verificaciones (b) y (c) -------------------------------------------------
    agua_500_ciclo1 = next(f for f in filas if f["J_Apm2"] == 500)["agua_ciclo1_mL_caso_base"]
    diff_vs_guia = abs(agua_500_ciclo1 - AGUA_968_GUIA)
    print(f"Verificación (b): agua ciclo 1, J=500 A/m2 (caso base) = {agua_500_ciclo1} mL "
          f"vs. referencia de la guía = {AGUA_968_GUIA} mL  ->  diferencia = {diff_vs_guia:.4f} mL")

    archivo_agua_ciclo = RESULTADOS / "tabla_agua_ciclo.csv"
    print(f"\nVerificación (c), contra {archivo_agua_ciclo.relative_to(RAIZ)}:")
    with open(archivo_agua_ciclo, newline="") as fh:
        ref_estable = {int(float(row["J_Apm2"])): float(row["agua_por_ciclo_estable_mL"])
                       for row in csv.DictReader(fh)}
    for fila in filas:
        J = fila["J_Apm2"]
        propio = fila["agua_ciclo_estable_mL_caso_nuevo"]
        ref = ref_estable.get(J)
        diff = abs(propio - ref) if ref is not None else None
        print(f"  J={J}: este_script={propio}  tabla_agua_ciclo={ref}  "
              f"diferencia={diff if diff is not None else 'N/A'}")

    # --- Figura: agua neta por ciclo vs. ciclo, con marca en ciclo 1 y banda estable
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)
    for ax, J in zip(axes, CORRIENTES):
        res = resultados[J]
        agua_por_ciclo = agua_por_ciclo_array_mL(res)
        ciclos = np.arange(1, len(agua_por_ciclo) + 1)

        ax.axvspan(CICLO_INICIO_ESTABLE, N_CICLOS, color="tab:gray", alpha=0.2,
                   label="régimen estable" if J == CORRIENTES[0] else None)
        ax.plot(ciclos, agua_por_ciclo, color="tab:blue", linewidth=1.5, marker="o",
               markersize=3, label="agua por ciclo" if J == CORRIENTES[0] else None)
        ax.scatter([1], [agua_por_ciclo[0]], color="tab:red", s=80, zorder=5,
                  label="caso base (ciclo 1)" if J == CORRIENTES[0] else None)

        ax.set_xlabel("número de ciclo")
        ax.set_title(f"J = {J:.0f} A/m2")
    axes[0].set_ylabel("agua ganada por el catolito [mL/ciclo], + = el catolito gana agua")
    axes[0].legend(loc="lower right", fontsize=8)
    fig.suptitle("Fig. extra -- Agua neta por ciclo: caso base (ciclo 1) vs. régimen estable (caso nuevo)")
    fig.tight_layout()
    ruta_fig = SALIDA / "P28_fig_base_vs_nuevo.png"
    fig.savefig(ruta_fig, dpi=200, bbox_inches="tight")   # evita que el ylabel se corte

    # --- LEEME_base_vs_nuevo.md ---------------------------------------------------
    with open(SALIDA / "LEEME_base_vs_nuevo.md", "w") as fh:
        fh.write("# Caso base vs. caso nuevo\n\n")
        fh.write("## Qué hace el script\n\n")
        fh.write("`resultados_extra/P28_base_vs_nuevo.py`. NO simula nada: lee los .npz de "
                 "35 ciclos ya guardados y `resultados/tabla2_dia.csv`, e importa funciones "
                 "ya existentes (`cargar_resultado`, `agua_por_ciclo_estable`). Compara el "
                 "agua ganada por el catolito en el ciclo 1 (lo que da el código recibido, "
                 "caso base) contra el régimen estable de 35 ciclos (caso nuevo), y agrega "
                 "el agua/costo por día (solo disponible en el caso nuevo).\n\n")
        fh.write("## Archivos de entrada (con fecha de modificación)\n\n")
        for J in CORRIENTES:
            fh.write(f"- `resultados/P28_n{N_CICLOS}_J{J:.0f}.npz`: modificado {mtimes[J]}\n")
        fh.write(f"- `{archivo_tabla2.relative_to(RAIZ)}` (leído, no recalculado)\n")
        fh.write(f"- `resultados/tabla_agua_ciclo.csv` (leído solo para la verificación (c))\n\n")
        fh.write(f"Los 3 `.npz` son posteriores a la corrección de `submesh.py` (commit "
                 f"`c2c8723`, {FECHA_FIX_SUBMESH}). "
                 f"{'Ninguno es anterior.' if ok_fechas else 'AVISO: alguno es anterior, revisar arriba.'}\n\n")
        fh.write("## Cómo reproducirlo\n\n```\npython resultados_extra/P28_base_vs_nuevo.py\n```\n\n")
        fh.write("## Números clave (sin interpretar)\n\n```\n")
        for fila in filas:
            fh.write(f"J={fila['J_Apm2']}: ciclo1(base)={fila['agua_ciclo1_mL_caso_base']} mL, "
                     f"estable(nuevo)={fila['agua_ciclo_estable_mL_caso_nuevo']} mL, "
                     f"diff_relativa={fila['diferencia_relativa_pct']}%, "
                     f"cambio_vol_35c(nuevo)={fila['cambio_volumen_35ciclos_pct_caso_nuevo']}%, "
                     f"agua_dia(nuevo)={fila['agua_dia_mL_celda_caso_nuevo']} mL, "
                     f"costo_dia(nuevo)={fila['costo_clp_dia_celda_caso_nuevo']} CLP\n")
        fh.write(f"\nVerificación (b): ciclo1 J=500 = {agua_500_ciclo1} mL vs. guía "
                 f"{AGUA_968_GUIA} mL (diferencia {diff_vs_guia:.4f} mL)\n")
        fh.write(f"Verificación (d): error de balance, J=1000 ciclo1 carga = "
                 f"{err_ciclo1_carga:.2f} %\n")
        fh.write("```\n")

    print(f"\nArchivos escritos en {SALIDA}:")
    for ruta in (ruta_csv1, ruta_md1, ruta_fig, SALIDA / "LEEME_base_vs_nuevo.md"):
        print(f"  {ruta}")

"""
P28_paso8_estrategia.py
========================
Paso 8 de la guía P28: conecta `aplicar_estrategia` (src/estrategias_agua.py) con los
datos reales de 35 ciclos (generados por `P28_resultados_n35.py`, guardados en
resultados/P28_n35_J*.npz) para theta = 1 % y 5 %, y calcula el agua repuesta por día.

IMPORTANTE: ciclos_por_dia NO tiene un valor por defecto -- hay que declararlo
explícitamente (como argumento de línea de comandos o al llamar a la función), porque
es un supuesto operativo de la instalación, no algo que el código deba decidir.

No modifica rfbmodel1D ni iiq3843_utils.py. Requiere que ya existan los .npz de
resultados/ (correr primero P28_resultados_n35.py, ~45 min).

    python tutoriales/P28_paso8_estrategia.py --ciclos_por_dia 4
"""
import argparse
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from estrategias_agua import aplicar_estrategia  # noqa: E402

SALIDA = RAIZ / "resultados"
V_W = 1.809e-5     # volumen molar del agua líquida [m3/mol]
V0 = 0.5e-3        # volumen del tanque de catolito [m3] (0.5 L)
CORRIENTES = (250.0, 500.0, 1000.0)
N_CICLOS = 35
CICLO_INICIO_ESTABLE = 10   # a partir de qué ciclo se considera régimen estable (ver Etapa A)


def cargar_resultado(J):
    """Carga el .npz de 35 ciclos para la corriente J, generado por P28_resultados_n35.py."""
    archivo = SALIDA / f"P28_n{N_CICLOS}_J{J:.0f}.npz"
    if not archivo.exists():
        raise FileNotFoundError(
            f"No existe {archivo}. Corra primero: python tutoriales/P28_resultados_n35.py")
    with np.load(archivo) as datos:
        return {k: datos[k] for k in datos.files}


def agua_por_ciclo_estable(res):
    """Agua ganada por el catolito EN cada ciclo [mL], a partir de CICLO_INICIO_ESTABLE,
    y su promedio (ver Etapa A, punto 1: no es perfectamente constante, hay una deriva
    pequeña -- se reporta también la deriva total para que quede declarada)."""
    agua_ciclo = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6   # mL acumulados por ciclo
    incrementos = np.diff(agua_ciclo)                                  # mL ganados EN cada ciclo
    estable = incrementos[CICLO_INICIO_ESTABLE - 2:]                   # ciclo k -> incrementos[k-2]
    deriva = (estable[-1] - estable[0]) / estable[0] * 100
    return estable.mean(), deriva


def resumen_paso8(ciclos_por_dia):
    """Imprime, para cada corriente y cada theta, el agua por ciclo (régimen estable),
    el agua por día (= agua_por_ciclo * ciclos_por_dia, NO depende de theta -- ver
    Etapa A, punto 3/4: theta solo determina cada cuánto se interviene), el número de
    intervenciones por día estimado, y lo observado en los 35 ciclos ya simulados."""
    if ciclos_por_dia <= 0:
        raise ValueError("ciclos_por_dia debe ser > 0 (es un supuesto, declárelo explícito)")

    print(f"ciclos_por_dia = {ciclos_por_dia} (supuesto declarado por el usuario)\n")
    for J in CORRIENTES:
        res = cargar_resultado(J)
        agua_ciclo_mL, deriva_pct = agua_por_ciclo_estable(res)
        agua_dia_mL = agua_ciclo_mL * ciclos_por_dia
        print(f"J = {J:.0f} A/m2: agua/ciclo (ciclos {CICLO_INICIO_ESTABLE}-{N_CICLOS}) = "
              f"{agua_ciclo_mL:.4f} mL/ciclo (deriva {deriva_pct:+.2f} % de punta a punta)")
        print(f"  agua/dia = {agua_dia_mL:.4f} mL/dia  (no depende de theta)")
        for theta in (0.01, 0.05):
            eventos, vol_total, _ = aplicar_estrategia(res["t"], res["agua_acumulada"], theta)
            intervenciones_dia = agua_dia_mL / (theta * V0 * 1e6)
            print(f"  theta={theta:.0%}: {len(eventos)} eventos observados en {N_CICLOS} ciclos "
                  f"reales, volumen movido en esos {N_CICLOS} ciclos = {vol_total*1e6:.4f} mL; "
                  f"intervenciones/dia estimadas = {intervenciones_dia:.2f}")
        print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ciclos_por_dia", type=float, required=True,
                        help="Ciclos de carga/descarga por día de la instalación (supuesto declarado, sin valor por defecto)")
    args = parser.parse_args()
    resumen_paso8(args.ciclos_por_dia)

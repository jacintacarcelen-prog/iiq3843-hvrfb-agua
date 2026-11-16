"""
P28_ciclado.py
==============
Paso 5 de la guía P28: envuelve el lazo de carga/descarga de P28_inicio.py en una
función ciclar(J, n) que corre n ciclos (carga + descarga) a una corriente J fija
[A/m2], y entrega el agua acumulada por el catolito como una curva CONTINUA en el
tiempo (no solo un número por ciclo), más los flujos de agua separados por
mecanismo (difusión y arrastre electro-osmótico).

No modifica rfbmodel1D ni iiq3843_utils.py: solo usa las funciones que ya existen
ahí, igual que hace P28_inicio.py.

    python tutoriales/P28_ciclado.py
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from iiq3843_utils import (configurar, construir_celda, integrar, cambiar_operacion,
                           flujos_agua_membrana, area_celda)

SALIDA = Path("resultados"); SALIDA.mkdir(exist_ok=True)
T_TRAMO = 1800.0         # duración de cada tramo, carga o descarga [s] (30 min)
V_W = 1.809e-5           # volumen molar del agua líquida [m3/mol] (MembraneParams.V_w)

# Configuración global del modelo (temperatura, caudal, malla). Se fija UNA sola vez
# aquí, no dentro de ciclar: son atributos de clase que valen para toda la sesión.
configurar(T_C=32.0, NC=100, NM=60)


def ciclar(J, n):
    """Corre n ciclos (carga + descarga) a corriente J [A/m2] fija, partiendo
    siempre de SOC 0.5 (igual que P28_inicio.py).

    Arma una celda NUEVA cada vez que se llama (por eso la función solo necesita
    J y n: no recibe la celda de afuera).

    Devuelve un diccionario con:
      t               : tiempo desde el inicio de esta corrida [s], un valor por
                        cada paso que dio el solver (no equiespaciado)
      N_dif_medio     : flujo de difusión en el tiempo, promedio sobre las caras
                        interiores de la membrana [mol/m2/s]
      N_eod_medio     : flujo de arrastre electro-osmótico en el tiempo, promedio
                        sobre las caras interiores [mol/m2/s]
      agua_acumulada  : agua neta ganada por el catolito desde t=0 hasta cada
                        instante [mol]. Es una curva continua: NO se reinicia
                        entre ciclos.
      fin_ciclo       : índices (dentro de "t" y "agua_acumulada") donde termina
                        cada uno de los n ciclos. Sirve para leer, por ejemplo,
                        "agua_acumulada[fin_ciclo[0]]" = agua ganada en el ciclo 1.
      error_balance   : error de balance de agua de la membrana [%], uno por cada
                        tramo (carga o descarga) -> longitud 2*n
    """
    # 1. Celda nueva y limpia, ya en modo galvanostático a +J (primer tramo: carga)
    cell, y, yp = construir_celda(0.5, "galvanostatico", +J)
    A = area_celda(cell)
    c_f, dx_m = cell.membrane.c_f, cell._dx_m

    # Aquí se va guardando, paso a paso del solver, todo lo que se necesita después
    reg = {k: [] for k in ("t", "N_dif_medio", "N_eod_medio", "N_cara1", "N_caraN",
                           "lam0", "W_int")}
    t_ini = 0.0
    fin_ciclo = []
    error_balance = []

    for ciclo in range(n):
        for j in (+J, -J):                                    # carga y luego descarga
            # La celda ya queda en +J al construirla: solo hay que cambiar la
            # operación cuando el tramo que sigue es distinto del que ya está activo.
            if not (ciclo == 0 and j == +J):
                y, yp = cambiar_operacion(cell, y, "galvanostatico", j)
            sol = integrar(cell, y, yp, T_TRAMO)                # pasos del solver: NO usar n_salidas aquí
            for k in range(sol.t.size):
                f = flujos_agua_membrana(cell, sol.y[:, k], sol.t[k])
                lam = cell.split_state(sol.y[:, k])["membrane"][:, 0]
                N = f["N_dif"] + f["N_eod"]                     # flujo total en caras interiores
                reg["t"].append(t_ini + sol.t[k])
                reg["N_dif_medio"].append(f["N_dif"].mean())
                reg["N_eod_medio"].append(f["N_eod"].mean())
                reg["N_cara1"].append(N[0]); reg["N_caraN"].append(N[-1])
                reg["lam0"].append(lam[0])
                reg["W_int"].append(c_f * np.sum(lam[1:-1] * dx_m[1:-1]))

            # Balance de agua de los volúmenes interiores de la membrana, SOLO para
            # este tramo (los últimos sol.t.size valores que se acaban de agregar).
            # Misma fórmula que P28_inicio.py: dW interior debe igualar lo que entra
            # menos lo que sale por las caras interiores 1 y N.
            t_tramo  = np.array(reg["t"][-sol.t.size:])
            W_tramo  = np.array(reg["W_int"][-sol.t.size:])
            N1_tramo = np.array(reg["N_cara1"][-sol.t.size:])
            NN_tramo = np.array(reg["N_caraN"][-sol.t.size:])
            dW   = W_tramo[-1] - W_tramo[0]
            integral = np.trapezoid(N1_tramo - NN_tramo, t_tramo)
            error_balance.append(abs(dW - integral) / abs(dW) * 100)

            t_ini += sol.t[-1]
            y = sol.y[:, -1]
        fin_ciclo.append(len(reg["t"]) - 1)    # último índice de este ciclo (carga+descarga)

    r = {k: np.array(v) for k, v in reg.items()}

    # 2. Agua acumulada por el catolito, como curva continua en el tiempo.
    #    Es la misma idea que el cálculo final de P28_inicio.py (cara interior 1
    #    + corrección por el agua guardada en la rebanada 0), pero aplicada paso
    #    a paso en vez de una sola vez al final, para no perder la evolución
    #    dentro de cada ciclo ni entre ciclos.
    dt          = np.diff(r["t"])
    incremento  = 0.5 * (r["N_cara1"][1:] + r["N_cara1"][:-1]) * dt   # regla del trapecio, tramo a tramo
    integral_acumulada = np.concatenate([[0.0], np.cumsum(incremento)])  # integral de N_cara1 desde t=0
    correccion  = c_f * dx_m[0] * (r["lam0"] - r["lam0"][0])             # cambio de agua en la rebanada 0
    agua_entra_membrana = integral_acumulada + correccion                # agua que entró a la membrana
    agua_acumulada = -agua_entra_membrana * A                            # lo que entra a la membrana sale del catolito

    return {
        "t": r["t"],
        "N_dif_medio": r["N_dif_medio"],
        "N_eod_medio": r["N_eod_medio"],
        "agua_acumulada": agua_acumulada,
        "fin_ciclo": np.array(fin_ciclo),
        "error_balance": np.array(error_balance),
    }


def verificar_reposo(J=500.0, t_reposo=300.0):
    """Paso 6: con corriente cero, el arrastre electro-osmótico debe ser cero."""
    cell, y, yp = construir_celda(0.5, "galvanostatico", +J)
    y, yp = cambiar_operacion(cell, y, "galvanostatico", 0.0)      # tramo de reposo, i = 0
    sol = integrar(cell, y, yp, t_reposo)
    f = flujos_agua_membrana(cell, sol.y[:, -1], sol.t[-1])
    return np.max(np.abs(f["N_eod"]))


def mecanismo_dominante(t, N_dif_medio, N_eod_medio):
    """Paso 7: compara cuánta agua movió la difusión vs. el arrastre, por separado
    en carga y en descarga.

    Importante: NO se suman los valores de N_dif_medio/N_eod_medio tal cual.
    El solver da pasos de tiempo desiguales, así que sumar los valores sin más le
    daría más peso a los tramos donde dio más pasos. Lo correcto es integrar en
    el tiempo (como ya se hace para el balance y el agua acumulada): eso da, en
    mol/m2, cuánta agua movió cada mecanismo.

    Tampoco se puede aplicar la integral directamente sobre todo el arreglo
    separando solo "instantes de carga" vs "instantes de descarga": como esos
    instantes NO son continuos en el tiempo (se van salteando tramos), NumPy
    integraría también el salto entre un tramo y el siguiente como si fuera
    tiempo real. Por eso se integra tramo por tramo (cada tramo SÍ es continuo)
    y después se suman los resultados de todos los tramos de carga entre sí, y
    los de descarga entre sí.

    t, N_dif_medio, N_eod_medio: arreglos que devuelve ciclar (pueden venir de
    varios ciclos). Cada tramo dura T_TRAMO; como se alternan, el tramo 0 es
    carga, el 1 descarga, el 2 carga, etc.

    Devuelve {"carga": {...}, "descarga": {...}}, cada uno con el agua movida
    por difusión y por arrastre [mol/m2] (sumada sobre todos los tramos de ese
    tipo), el mecanismo que domina y cuántas veces más grande es que el otro.
    """
    tramo_idx = np.floor(t / T_TRAMO + 1e-9).astype(int)   # 0=carga, 1=descarga, 2=carga, ...
    dif_por_tipo = {"carga": 0.0, "descarga": 0.0}
    eod_por_tipo = {"carga": 0.0, "descarga": 0.0}
    for idx in np.unique(tramo_idx):
        m = tramo_idx == idx                                # un solo tramo: SÍ es continuo en t
        tipo = "carga" if idx % 2 == 0 else "descarga"
        dif_por_tipo[tipo] += np.trapezoid(N_dif_medio[m], t[m])
        eod_por_tipo[tipo] += np.trapezoid(N_eod_medio[m], t[m])

    resultado = {}
    for tipo in ("carga", "descarga"):
        dif_total, eod_total = dif_por_tipo[tipo], eod_por_tipo[tipo]
        if abs(dif_total) >= abs(eod_total):
            ganador, razon = "difusión", abs(dif_total) / abs(eod_total)
        else:
            ganador, razon = "arrastre", abs(eod_total) / abs(dif_total)
        resultado[tipo] = {"dif_total": dif_total, "eod_total": eod_total,
                            "ganador": ganador, "razon": razon}
    return resultado


if __name__ == "__main__":
    print(f"i = 0: máx |N_eod| = {verificar_reposo():.3e} mol/m2/s")

    # --- Paso 7: correr los 3 ciclos para las 3 corrientes del Paso 4 -----------
    CORRIENTES = (250.0, 500.0, 1000.0)
    N_CICLOS = 3
    resultados = {J: ciclar(J, N_CICLOS) for J in CORRIENTES}

    # Verificación de reproducibilidad (Paso 1/6): el primer ciclo de J=500 debe
    # dar lo mismo que P28_inicio.py. Se reutiliza de la corrida de 3 ciclos de
    # arriba (el primer ciclo de esa corrida es idéntico a un ciclo solo).
    res500 = resultados[500.0]
    agua_ciclo1 = res500["agua_acumulada"][res500["fin_ciclo"][0]]
    print(f"Agua neta ganada por el catolito en 1 ciclo (J=500): {agua_ciclo1:.3e} mol "
          f"= {agua_ciclo1 * V_W * 1e6:.3f} mL")
    for k, err in enumerate(res500["error_balance"][:2]):          # solo el 1er ciclo: 2 tramos
        nombre = "carga" if k % 2 == 0 else "descarga"
        print(f"{nombre} (ciclo 1): error de balance de la membrana = {err:.2f} %")

    # --- Fig. 1: flujo por mecanismo vs. tiempo, en UN ciclo (J = 500) ----------
    i_fin1 = res500["fin_ciclo"][0] + 1                 # +1 para incluir el último punto del ciclo
    tm1 = res500["t"][:i_fin1] / 60
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    ax1.plot(tm1, res500["N_dif_medio"][:i_fin1] * 1e3, label="difusión (media en caras)")
    ax1.plot(tm1, res500["N_eod_medio"][:i_fin1] * 1e3, label="arrastre (media en caras)")
    ax1.set(xlabel="t [min]", ylabel="flujo de agua [mmol/m2/s], +x hacia el ánodo",
            title="Fig. 1 — Flujo de agua por mecanismo (J = 500 A/m2, 1 ciclo)")
    ax1.legend()
    fig1.tight_layout()
    fig1.savefig(SALIDA / "P28_fig1_mecanismos.png", dpi=110)

    # --- Fig. 2: agua acumulada en el catolito vs. número de ciclo, 3 corrientes -
    ciclos = np.arange(1, N_CICLOS + 1)
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    for J in CORRIENTES:
        res = resultados[J]
        agua_por_ciclo = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6   # mol -> mL
        ax2.plot(ciclos, agua_por_ciclo, marker="o", label=f"J = {J:.0f} A/m2")
    ax2.set(xlabel="número de ciclo", ylabel="agua acumulada en el catolito [mL]",
            title="Fig. 2 — Agua acumulada vs. número de ciclos")
    ax2.set_xticks(ciclos)
    ax2.legend()
    fig2.tight_layout()
    fig2.savefig(SALIDA / "P28_fig2_ciclos.png", dpi=110)

    # --- Mecanismo dominante en carga y en descarga, para cada corriente --------
    for J in CORRIENTES:
        res = resultados[J]
        dom = mecanismo_dominante(res["t"], res["N_dif_medio"], res["N_eod_medio"])
        print(f"\nJ = {J:.0f} A/m2:")
        for tramo, d in dom.items():
            print(f"  {tramo}: domina {d['ganador']} ({d['razon']:.1f}x más grande) "
                  f"[difusión = {d['dif_total']:.3e} mol/m2, arrastre = {d['eod_total']:.3e} mol/m2]")

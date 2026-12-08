"""
P28_figura_principal.py
========================
Figura principal del README, de DOS paneles, guardada como
resultados/P28_fig_principal.png (dpi=200):

  (a) Agua neta por ciclo, por mecanismo -- barras agrupadas por corriente
      (J = 250, 500, 1000 A/m2), con 3 barras cada una: difusión, arrastre y
      neto (agua ganada por el catolito), en mL por ciclo, régimen estable
      (ciclos 10-35).
  (b) Volumen del catolito V/V0 [%] vs. número de ciclo (1 a 35), para
      J = 250 A/m2: sin estrategia, con estrategia theta=1% y theta=5%
      (sin cambios respecto a la versión de un solo panel).

CONVENCIÓN DE SIGNO (solo aplica al panel (a); el panel (b) es un volumen,
no tiene signo direccional):
  - El cálculo por mecanismo (difusión/arrastre) usa, como el resto del
    proyecto (Fig. 1, tabla_por_tramo, tabla_agua_ciclo de P28_tablas.py),
    +x hacia el ánodo. Ahí la difusión neta por ciclo sale NEGATIVA y el
    arrastre neto sale POSITIVO (ver resultados/tabla_agua_ciclo.csv).
  - Panel (a): para que se lea "a ojo" sin tener que pensar en +x, se invierte
    el signo de ambos mecanismos, de modo que POSITIVO = el catolito gana agua
    (igual convención que "agua_acumulada" / "neto"). Por eso la difusión
    aparece positiva y el arrastre negativo en el panel (a), al revés que en
    tabla_agua_ciclo.csv -- es la MISMA cantidad física, con el signo dado
    vuelta a propósito para este panel.
  - Panel (b) (V/V0 en %) no usa esta convención en absoluto: es un volumen
    (una cantidad escalar, sin dirección), no un flujo.

Lee resultados/P28_n35_J{250,500,1000}.npz (generados por P28_resultados_n35.py)
y usa `aplicar_estrategia` de src/estrategias_agua.py TAL COMO ESTÁ, sin tocarla
(ya devuelve, como tercer valor, la trayectoria V(t) con la estrategia aplicada).

El cálculo de agua por mecanismo y por ciclo (panel a) es el MISMO que usa
tutoriales/P28_tablas.py (función `_agua_y_mecanismo_por_ciclo`, detrás de
`tabla_agua_ciclo`), pero se reescribe acá en vez de importarlo: importar
P28_tablas.py arrastra su cadena de imports (P28_ciclado -> iiq3843_utils ->
rfbmodel1D/solve_dae), que tarda ~4 s solo en cargar -- nada comparado con una
simulación, pero sí mucho para un script que debe ser casi instantáneo y que
solo necesita ~15 líneas de ese cálculo.

Este script NO modifica ningún archivo existente (ni rfbmodel1D, ni
iiq3843_utils.py, ni P28_inicio.py, ni estrategias_agua.py, ni P28_ciclado.py,
ni P28_tablas.py, ni P28_paso8_estrategia.py): solo lee los .npz y escribe la
figura nueva.

Para reproducir:

    python tutoriales/P28_figura_principal.py
"""
import sys
import time
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from estrategias_agua import aplicar_estrategia, V0_DEFECTO, V_W_DEFECTO  # noqa: E402

SALIDA = RAIZ / "resultados"
V_W = V_W_DEFECTO
V0 = V0_DEFECTO
CICLO_INICIO_ESTABLE = 10      # mismo criterio que P28_tablas.py (ciclos 10-35)

CORRIENTES = (250.0, 500.0, 1000.0)   # panel (a): las 3 corrientes
J_PANEL_B = 250.0                     # panel (b): una sola corriente
THETAS = (0.01, 0.05)
COLOR_SIN = "tab:red"
COLORES_THETA = {0.01: "tab:blue", 0.05: "tab:green"}
COLORES_MECANISMO = {"difusión": "tab:gray", "arrastre": "tab:orange", "neto": "tab:purple"}
# Paleta distinta de la del panel (b) (rojo/azul/verde) a propósito: ningún
# color debe significar dos cosas distintas dentro de la misma figura.

# Valores de referencia para verificar el panel (a) (mL/ciclo, ya con el signo
# de "positivo = el catolito gana agua"; vienen de resultados/tabla_agua_ciclo.csv
# con el signo de difusión/arrastre invertido, ver docstring de arriba).
REFERENCIA_PANEL_A = {
    250.0:  {"difusión": 1.035, "arrastre": -0.011, "neto": 1.024},
    500.0:  {"difusión": 1.034, "arrastre": -0.047, "neto": 0.986},
    1000.0: {"difusión": 0.976, "arrastre": -0.184, "neto": 0.791},
}
TOLERANCIA_MLPORCICLO = 0.002


def cargar_npz(J):
    with np.load(SALIDA / f"P28_n35_J{J:.0f}.npz") as datos:
        return {k: datos[k] for k in datos.files}


def difusion_y_arrastre_por_ciclo(res):
    """Agua movida por difusión y por arrastre EN cada ciclo completo [mL],
    sumando sus 2 tramos (carga+descarga). Mismo cálculo que
    P28_tablas.py:_agua_y_mecanismo_por_ciclo, convención +x hacia el ánodo
    (sin invertir todavía -- la inversión de signo para el panel (a) se hace
    en quien llama a esta función)."""
    A = float(res["area"])
    t, N_dif, N_eod = res["t"], res["N_dif_medio"], res["N_eod_medio"]
    fin_tramo = res["fin_tramo"]

    dif_por_ciclo, eod_por_ciclo = [], []
    inicio = 0
    for k, fin in enumerate(fin_tramo):
        sl = slice(inicio, fin + 1)
        dif_mL = np.trapezoid(N_dif[sl], t[sl]) * A * V_W * 1e6
        eod_mL = np.trapezoid(N_eod[sl], t[sl]) * A * V_W * 1e6
        if k % 2 == 0:       # carga: abre un ciclo nuevo
            dif_por_ciclo.append(dif_mL)
            eod_por_ciclo.append(eod_mL)
        else:                # descarga: se suma al mismo ciclo
            dif_por_ciclo[-1] += dif_mL
            eod_por_ciclo[-1] += eod_mL
        inicio = fin + 1
    return np.array(dif_por_ciclo), np.array(eod_por_ciclo)


def agua_por_mecanismo_estable(res):
    """Promedio en el régimen estable (ciclos 10-35) de difusión, arrastre y
    neto [mL/ciclo], YA con el signo del panel (a) (positivo = el catolito
    gana agua)."""
    dif_por_ciclo, eod_por_ciclo = difusion_y_arrastre_por_ciclo(res)
    dif_estable = -dif_por_ciclo[CICLO_INICIO_ESTABLE - 1:].mean()   # signo invertido
    eod_estable = -eod_por_ciclo[CICLO_INICIO_ESTABLE - 1:].mean()   # signo invertido

    agua_ciclo_mL = res["agua_acumulada"][res["fin_ciclo"]] * V_W * 1e6
    agua_por_ciclo = np.diff(np.concatenate([[0.0], agua_ciclo_mL]))
    neto_estable = agua_por_ciclo[CICLO_INICIO_ESTABLE - 1:].mean()  # ya en esa convención

    return dif_estable, eod_estable, neto_estable


if __name__ == "__main__":
    t0 = time.time()

    # ==========================================================================
    # Panel (a): agua neta por ciclo, por mecanismo, para las 3 corrientes
    # ==========================================================================
    valores_panel_a = {}
    for J in CORRIENTES:
        res = cargar_npz(J)
        dif, eod, neto = agua_por_mecanismo_estable(res)
        valores_panel_a[J] = {"difusión": dif, "arrastre": eod, "neto": neto}

    print("Verificación panel (a) (mL/ciclo, tolerancia "
          f"{TOLERANCIA_MLPORCICLO} mL):")
    todo_ok_a = True
    for J in CORRIENTES:
        for mecanismo, esperado in REFERENCIA_PANEL_A[J].items():
            obtenido = valores_panel_a[J][mecanismo]
            diff = abs(obtenido - esperado)
            ok = diff <= TOLERANCIA_MLPORCICLO
            todo_ok_a &= ok
            print(f"  J={J:.0f} {mecanismo:>9}: obtenido={obtenido:+.4f}  "
                  f"esperado={esperado:+.4f}  diff={diff:.4f}  {'OK' if ok else 'FUERA DE TOLERANCIA'}")
    print(f"  -> panel (a): {'TODO OK' if todo_ok_a else 'HAY VALORES FUERA DE TOLERANCIA'}")

    # ==========================================================================
    # Panel (b): V/V0 vs. ciclo, J=250, sin estrategia / theta=1% / theta=5%
    # (idéntico al cálculo de la versión anterior de este script)
    # ==========================================================================
    res_b = cargar_npz(J_PANEL_B)
    t = res_b["t"]
    agua_acumulada = res_b["agua_acumulada"]
    fin_ciclo = res_b["fin_ciclo"]
    ciclos = np.arange(1, len(fin_ciclo) + 1)

    V_sin = V0 + V_W * agua_acumulada
    V_sin_pct = V_sin[fin_ciclo] / V0 * 100

    curva_theta, correcciones = {}, {}
    for theta in THETAS:
        eventos, volumen_total, V_con = aplicar_estrategia(t, agua_acumulada, theta)
        curva_theta[theta] = V_con[fin_ciclo] / V0 * 100
        correcciones[theta] = len(eventos)

    desviacion_max_sin_pct = V_sin_pct.max() - 100
    print(f"\nVerificación panel (b) (J={J_PANEL_B:.0f} A/m2, 35 ciclos):")
    print(f"  sin estrategia: desviación máxima = {desviacion_max_sin_pct:.2f} % de V0 "
          f"(esperado ~7.12 %)")
    for theta in THETAS:
        esperado = 7 if theta == 0.01 else 1
        ok = correcciones[theta] == esperado
        print(f"  theta={theta:.0%}: {correcciones[theta]} correcciones "
              f"(esperado {esperado}) {'OK' if ok else 'FUERA DE TOLERANCIA'}")

    # ==========================================================================
    # Figura de dos paneles
    # ==========================================================================
    fig, (axa, axb) = plt.subplots(1, 2, figsize=(11, 4.5))

    # --- Panel (a): barras agrupadas por corriente ---------------------------
    mecanismos = ("difusión", "arrastre", "neto")
    x = np.arange(len(CORRIENTES))
    ancho = 0.25
    for i, mecanismo in enumerate(mecanismos):
        valores = [valores_panel_a[J][mecanismo] for J in CORRIENTES]
        barras = axa.bar(x + (i - 1) * ancho, valores, ancho,
                          label=mecanismo, color=COLORES_MECANISMO[mecanismo])
        axa.bar_label(barras, fmt="%.3f", fontsize=8, padding=2)

    axa.axhline(0, color="black", linewidth=0.8)
    axa.set_xticks(x)
    axa.set_xticklabels([f"{J:.0f}" for J in CORRIENTES])
    axa.set(xlabel="J [A/m2]",
            ylabel="agua por ciclo [mL], + = el catolito gana agua",
            title="(a) Agua neta por ciclo, por mecanismo (ciclos 10-35)")
    # Las 3 corrientes tienen una barra "difusión"/"neto" alta (~1 mL); se sube
    # el techo del eje para abrir una franja vacía arriba y poner la leyenda
    # ahí, en vez de tapar las etiquetas de las barras.
    axa.set_ylim(top=1.4)
    axa.legend(loc="upper center", ncol=3)

    # --- Panel (b): V/V0 vs. ciclo (igual que antes) --------------------------
    axb.plot(ciclos, V_sin_pct, color=COLOR_SIN, linewidth=2, label="sin estrategia")
    axb.plot(ciclos, curva_theta[0.01], color=COLORES_THETA[0.01], linewidth=2,
             label="con estrategia (θ = 1 %)")
    axb.plot(ciclos, curva_theta[0.05], color=COLORES_THETA[0.05], linewidth=2,
             label="con estrategia (θ = 5 %)")
    for theta in THETAS:
        axb.axhline(100 * (1 + theta), linestyle="--", color=COLORES_THETA[theta],
                    linewidth=1, alpha=0.7)
    axb.set(xlabel="número de ciclo", ylabel="volumen del catolito, V/V0 [%]",
            title=f"(b) Volumen del catolito vs. ciclos (J = {J_PANEL_B:.0f} A/m2)")
    axb.legend(loc="upper left")

    fig.tight_layout()
    ruta_fig = SALIDA / "P28_fig_principal.png"
    fig.savefig(ruta_fig, dpi=200)

    print(f"\nFigura guardada en {ruta_fig}")
    print(f"Tiempo total: {time.time() - t0:.2f} s")

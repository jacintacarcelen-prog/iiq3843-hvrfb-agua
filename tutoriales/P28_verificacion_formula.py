"""
P28_verificacion_formula.py
============================
Paso 2 de la guía P28: verificar a mano, en una cara interior de la membrana, que

    N = -D * Δλ/Δx + ξ * i / (F * c_f)

coincide con lo que calcula el código (`flujos_agua_membrana`, que a su vez reproduce
`membrane_residual`). No modifica P28_inicio.py (que ya imprime los ingredientes de
esta cuenta, pero no hace la comparación): este script hace la cuenta completa y la
deja como evidencia reproducible.

No modifica rfbmodel1D ni iiq3843_utils.py: solo usa las funciones que ya existen.

    python tutoriales/P28_verificacion_formula.py
"""
from iiq3843_utils import configurar, construir_celda, integrar, flujos_agua_membrana

J = 500.0
T_TRAMO = 1800.0
PASO = 10   # qué paso del solver usar (cualquiera dentro del tramo sirve)

if __name__ == "__main__":
    configurar(T_C=32.0, NC=100, NM=60)
    cell, y, yp = construir_celda(0.5, "galvanostatico", +J)
    sol = integrar(cell, y, yp, T_TRAMO)

    y_k, t_k = sol.y[:, PASO], sol.t[PASO]
    f = flujos_agua_membrana(cell, y_k, t_k)
    lam = cell.split_state(y_k)["membrane"][:, 0]

    # Ingredientes de la fórmula, en la primera cara interior (entre el nodo 0 y el 1)
    i_io, F, c_f = cell.i_io, cell.F, cell.membrane.c_f
    dx = cell._dx_face_m[0]
    lam0, lam1 = lam[0], lam[1]
    D = cell.membrane_water_diffusivity((lam0 + lam1) / 2, cell.membrane.diffusivity_model)
    # ξ se evalúa "aguas arriba" según el signo de la corriente (igual que en membrane_residual)
    xi = cell.EOD_coefficient(lam0 if i_io > 0 else lam1)

    # N a mano, con la fórmula de la guía
    N_mano = -D * (lam1 - lam0) / dx + xi * i_io / (F * c_f)

    # N del código: flujos_agua_membrana devuelve N_dif y N_eod ya multiplicados por c_f
    # (para dejarlos en mol H2O/m2/s), así que hay que dividir por c_f para comparar
    # contra la fórmula de la guía, que no lleva ese factor.
    N_codigo = (f["N_dif"][0] + f["N_eod"][0]) / c_f

    print(f"lam0={lam0:.6e}  lam1={lam1:.6e}  dx={dx:.6e}  i_io={i_io:.6e}")
    print(f"F={F:.6e}  c_f={c_f:.6e}  D={float(D):.6e}  xi={float(xi):.6e}")
    print(f"N a mano     = {N_mano:.8e}")
    print(f"N del código = {N_codigo:.8e}")
    print(f"diferencia relativa = {abs(N_mano - N_codigo) / abs(N_codigo) * 100:.6f} %")

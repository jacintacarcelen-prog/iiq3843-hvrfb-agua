"""
estrategias_agua.py
====================
Paso 5 de la guía P28: estrategia de reposición de agua por umbral.

Este archivo NO simula nada por su cuenta. Recibe el tiempo y el agua acumulada
que ya calculó `ciclar` (en tutoriales/P28_ciclado.py) y decide, con un criterio
de umbral, cuándo hay que reponer o retirar agua del catolito para volver al
volumen V0, y cuánta agua se mueve en total.

Modelo de volumen del catolito:
    V(t) = V0 + V_w * (agua ganada desde la última reposición)
donde:
    V0    : volumen del tanque de catolito [m3] (0.5 L por defecto)
    V_w   : volumen molar del agua líquida [m3/mol]
    theta : umbral relativo. Cuando |V - V0| / V0 > theta, se repone (o retira)
            agua hasta volver exactamente a V0.

Uso típico (desde tutoriales/, después de correr ciclar):

    from estrategias_agua import aplicar_estrategia
    eventos, volumen_total, V = aplicar_estrategia(res["t"], res["agua_acumulada"], theta=0.01)

Limitación declarada: el modelo (rfbmodel1D) mantiene el volumen del tanque constante
(dV/dt = 0 en tank_residual); por eso esta estrategia se evalúa a posteriori, sobre una
serie de agua acumulada ya simulada, y no realimenta el volumen de vuelta al solver.
"""
import numpy as np

V0_DEFECTO = 0.5e-3      # volumen del tanque de catolito [m3] (0.5 L)
V_W_DEFECTO = 1.809e-5   # volumen molar del agua líquida [m3/mol]


def aplicar_estrategia(t, agua_acumulada, theta, V0=V0_DEFECTO, V_w=V_W_DEFECTO):
    """Aplica una estrategia de reposición por umbral sobre una curva ya simulada.

    t               : tiempos [s] (arreglo que devuelve ciclar)
    agua_acumulada  : agua neta ganada por el catolito en cada instante [mol]
                      (arreglo que devuelve ciclar; agua_acumulada[0] debe ser 0)
    theta           : umbral relativo (por ejemplo 0.01 para 1 %, 0.05 para 5 %)
    V0, V_w         : volumen del tanque y volumen molar del agua

    Devuelve:
      eventos        : lista de diccionarios, uno por cada reposición/retiro, con
                        "t" (instante en que ocurrió), "volumen_movido" [m3]
                        (positivo = se repuso agua, negativo = se retiró), y
                        "V_antes" [m3] (volumen justo antes de corregir)
      volumen_total   : suma de |volumen_movido| de todos los eventos [m3]
      V               : volumen del tanque en el tiempo, CON la estrategia ya
                        aplicada [m3] (vuelve a V0 justo después de cada evento)
    """
    t = np.asarray(t, dtype=float)
    agua_acumulada = np.asarray(agua_acumulada, dtype=float)

    eventos = []
    volumen_total = 0.0
    # "referencia" es el agua acumulada (según ciclar) en el instante de la
    # última reposición. Al principio no ha habido ninguna, así que se usa el
    # primer valor de la curva (que es 0).
    referencia = agua_acumulada[0]
    V = np.empty_like(agua_acumulada)
    V[0] = V0

    for k in range(1, len(t)):
        # Agua ganada SOLO desde la última vez que se repuso (no desde t=0):
        # así no se cuenta dos veces el exceso que ya se corrigió antes.
        excedente = agua_acumulada[k] - referencia
        V[k] = V0 + V_w * excedente
        if abs(V[k] - V0) / V0 > theta:
            volumen_movido = V0 - V[k]          # cuánta agua hay que agregar (+) o sacar (-)
            volumen_total += abs(volumen_movido)
            eventos.append({"t": t[k], "volumen_movido": volumen_movido, "V_antes": V[k]})
            referencia = agua_acumulada[k]      # desde aquí se vuelve a contar el exceso
            V[k] = V0                           # el tanque queda otra vez en V0

    return eventos, volumen_total, V


if __name__ == "__main__":
    # Ejemplo chico, solo para ver que la función funciona (datos inventados,
    # NO vienen de una simulación real). Reemplázalo por res["t"] / res["agua_acumulada"]
    # de ciclar() cuando lo uses de verdad.
    t_demo = np.linspace(0, 3600 * 6, 500)            # 6 horas, de ejemplo
    agua_demo = 2e-4 * t_demo                          # agua acumulada creciendo de forma simple
    eventos, volumen_total, V_demo = aplicar_estrategia(t_demo, agua_demo, theta=0.01)
    print(f"Eventos de reposición/retiro: {len(eventos)}")
    print(f"Volumen total movido: {volumen_total * 1e6:.3f} mL")
    for ev in eventos:
        print(f"  t = {ev['t']/60:.1f} min, volumen movido = {ev['volumen_movido']*1e6:.3f} mL")

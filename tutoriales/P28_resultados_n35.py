"""
P28_resultados_n35.py
======================
Corrida larga para el Paso 8 (agua repuesta por día): corre ciclar(J, 35) para
J = 250, 500 y 1000 A/m2 y guarda el resultado completo de cada corriente en
resultados/, para no tener que repetir la simulación cada vez que se necesite
otra tabla o figura a partir de estos datos (balance de agua, agua/ciclo en el
régimen estable, eventos de la estrategia de reposición, etc.).

ADVERTENCIA: esto tarda bastante -- en esta máquina, las tres corrientes juntas
tardaron ~43 minutos (575 s + 605 s + 1400 s). J=1000 es la más lenta porque el
solver necesita más pasos para converger a corriente alta.

No modifica rfbmodel1D ni iiq3843_utils.py: solo usa ciclar(), ya definida en
P28_ciclado.py.

    python tutoriales/P28_resultados_n35.py
"""
import time
import numpy as np

from P28_ciclado import ciclar, SALIDA

CORRIENTES = (250.0, 500.0, 1000.0)
N_CICLOS = 35

if __name__ == "__main__":
    for J in CORRIENTES:
        t0 = time.time()
        res = ciclar(J, N_CICLOS)
        dt = time.time() - t0
        archivo = SALIDA / f"P28_n{N_CICLOS}_J{J:.0f}.npz"
        np.savez_compressed(archivo, **res)
        print(f"J={J:.0f}: ciclar({J:.0f},{N_CICLOS}) tardó {dt:.1f} s -> guardado en {archivo}")

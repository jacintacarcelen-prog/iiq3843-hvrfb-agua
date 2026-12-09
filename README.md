# iiq3843-hvrfb-agua
Modelamiento 1D transiente del transporte de agua en HVRFB

# transporte transiente de agua en celdas HVFRB

![Resultado principal](resultados/P28_fig_principal.png)

**Figura 1.** (a) Agua que gana el catolito por ciclo (mL, celda de 25 cm²), separada en difusión y arrastre electro-osmótico, a tres corrientes. Positivo = el catolito gana agua. (b) Volumen del catolito en 35 ciclos a 250 A/m², sin reposición y con reposición cuando se supera un umbral θ de 1 % o 5 %.

**Resultados principales**
- La difusión es la que más agua mueve (cerca de 1 mL por ciclo). El arrastre electro-osmótico la quita, y quita más al subir la corriente.
- Por eso el catolito gana menos agua al aumentar la corriente: 1,02 mL por ciclo a 250 A/m² y 0,80 mL a 1000 A/m².
- Sin hacer nada, en 35 ciclos a 250 A/m² el volumen del catolito sube cerca de 7 %.
- Reponer el agua cuando el volumen pasa un umbral lo mantiene cerca del volumen inicial: con 1 % hace falta reponer siete veces y con 5 %, una.

# 1. Tecnología e impacto en la transición energética

La bateria de flujo redox híbrida hidrógeno-vanadio HVRFB almacena energía eléctrica como energía química y la devuelve como electricidad cuando se necesita (Ye et al, 2025). Esta compuesta por una celda separada en dos por una membrana selectiva a protones (Barros et al, 2026). En un lado, hay un electrodo con catalizador por donde circula hidrogeno gaseoso y en el otro lado hay un electrodo de carbono por donde se bombea una solución acuosa de vanadio (VO^2+/VO2^+) desde un tanque externo (Ye et al., 2025). Ambos electrodos estan conectado por un circuito eléctrico externo por donde circulan electrones. 

La batería funciona con ciclos de carga y descarga. Siguiendo la convención de Ye et al (2025), el electrodo de hidrógeno se denomina ánodo (lado negativo) y el de vanadio se denomina cátodo (lado positivo). Durante la descarga, el H2 almacenado se oxida en el ánodo y libera protones y electrones. Los protones atraviesan la membrana y los electrones viajan por el circuito externo generando corriente eléctrica. Ambos llegan al lado del cátodo, donde el V(V) se reduce a V(IV). Durante la carga, una fuente externa invierte el proceso: el V(IV) se oxida a V(V) en el cátodo, y los protones cruzan la membrana hacia el ánodo, donde se reducen a H2 que es guardado en un tanque externo. (Yufit et al, 2013; Ye et al, 2025).

Esta bateria usa el mismo par de vanadio que la bateria de vanadio convencional, pero solo en un lado; lo que reduce a la mitad el electrolito de vanadio y esto reduce la dependencia del precio de este metal (Yufit et al, 2013). Además, las reacciones del hidrógeno son rápidas (Yufit et al., 2013; Ye et al.,2025), y al tener un lado gaseoso y el otro líquido, lo que cruza la membrana hacia la otra semicelda se separa con facilidad (Ye et al, 2025).

La naturaleza intermitende de las energías renovables representa un desafío crítico para la estabilidad de la red, lo que hace esencial el almacenamiento electroquímico de energía (Ortiz-Alfaro et al., 2026). La energía solar, por ejemplo, solo se produce durante el día por lo que para poder aprovecharla al máximo se necesita almacenar de una forma eficiente y lograr usarla en horas en las que no hay sol.

Al ser una batería de flujo, la HVRFB tiene una característica clave: la cantidad de energía que puede guardar depende del volumen de los tanques y de la concentración del electrolito, mientras que la potencia depende delárea de los electrodos, por lo que ambas se pueden aumentar por separado (Ortiz-Alfaro et al., 2026). Esto hace que sea útil para almacenar energía por varias horas, una necesidad cada vez más importante en la transición energética. 

Este desafío es especialmente visible en el norte de Chile. En 2025 se vertieron 6.205 Gwh de energía renovable en el país, con un 48,3% del vertimiento en la región de Antofagasta y un 28,4% en la de Atacama sumando un 76,7% entre ambas (de Vicente, 2026). Para aprovechar ese excedente, la capacidad de baterías en operación, pruebas o construcción pasó de 84 MW en 2023 a 11,2 GW. Hoy estas baterías abastecen el 80% de la demanda "punta" , de 18:00 a 22:00 h frente a un 1% en 2023, y en 2026 han desplazado 2,3 TWh de generación térmica (Argus Media, 2026). Por esto, el almacenamiento se considera de vital importancia para cumplir las metas de Chile de un 80% de electricidad renovable al 2030 y un 100% al 2050 (Argus Media, 2026). Las celdas HVRFB son una de las tecnologías que podrían contribuir a cumplir estas metas. Uno de sus desafíos es el manejo de agua en la celda, que es el problema que aborda el proyecto. 



# 2. Brecha, modificación y resultado principal

## 2.1 Por qué el agua es un problema
La membrana de la celda deja pasar protones, pero también agua. El agua cruza por dos caminos: por difusión, porque el contenido de agua de la membrana no es igual en sus dos lados, y por arrastre electro-osmótico, porque los protones que atraviesan la membrana con la corriente se llevan moléculas de agua con ellos (Barros et al., 2026). Como el sentido del arrastre cambia entre la carga y la descarga y el de la difusión no, estos dos flujos no se compensan, y en cada ciclo queda una pequeña cantidad neta de agua que pasa de un lado a otro. Ese desbalance se acumula ciclo tras ciclo: el volumen del electrolito de vanadio cambia (Perlini et al., 2026), el electrolito se diluye o se concentra, y la batería pierde capacidad hasta que alguien repone el agua. Por eso, para operar una HVRFB hay que saber cuánta agua se acumula y cuánta hay que reponer, y ese es el problema que aborda este proyecto.


## 2.2 Brecha encontrada en la literatura
Para mi charla relámpago 1 revisé trabajos sobre transporte de agua en baterías de flujo y busqué si alguno cumplía tres condiciones a la vez: celda híbrida H₂-vanadio, modelo 1D y evolución en el tiempo. Ninguno las cumplía:

- **Ye et al. (2025)** modela la celda H₂-vanadio, pero con un modelo 0D en estado estacionario, así que no resuelve el perfil dentro de la membrana ni la evolución ciclo a ciclo.
- **Perlini et al. (2026)** y **Knehr et al. (2012)** resuelven el agua en 1D y en el tiempo, pero para una batería de vanadio simétrica (VRFB), sin lado de hidrógeno.
- **Chinannai y Ju (2022)** modela la estructura híbrida gas-líquido (H₂-Br₂) en 3D y en el tiempo, pero con bromo y no con vanadio.

Cada trabajo cubría una parte y ninguno juntaba las tres, por lo que mi brecha fue la falta de un modelo del transporte de agua que combinara en un solo trabajo la estrucutra de H₂-vanadio de Ye et al. (2025), la resolución 1D y transiente de Perlini et al. (2026) y Knehr et al. (2012), y la estructura híbrida gas-líquido de Chinannai y Ju (2022). Sin ese modelo no se podía calcular cuánta agua gana o pierde el catolito ciclo tras ciclo, ni qué parte se debe a cada mecanismo, ni cuánta agua habría que reponer al día.

El equipo docente me entregó el código rfbmodel1D (Barros et al., 2026b), que resuelve en 1D y en el tiempo una celda HVRFB completa: el catolito en el electrodo poroso de vanadio, la membrana, la capa de difusión de gas del lado de hidrógeno y el tanque, acoplando el agua con los balances de especies, la cinética y el potencial. Junto con el modelo recibí un script de inicio que simula un solo ciclo de carga y descarga a 500 A/m², calcula los flujos de agua en la membrana separados en difusión y arrastre electro-osmótico, y estima cuánta agua gana el catolito en ese ciclo (en mol y mL). Este modelo si me aportó en la brecha que tenía ya que es 1D y a lo largo del tiempo de las celdas HVRFB, pero no alcanza para cumplir mis objetivos, porque (1) simula un solo ciclo y deja como tarea repetirlo, sin ninguna función que encadene ciclos ni entregue el agua acumulada como curva en el tiempo, que es lo que necesito para ver cómo se acumula ciclo tras ciclo; (2) calcula el balance de agua de la membrana una sola vez, al final de un ciclo, y no por tramo de carga y descarga ni para distintas corrientes; y (3) no incluye ninguna estrategia de reposición ni calcula el agua repuesta y su costo por día.

No cambié las ecuaciones del modelo: el archivo que las contiene (`dae_residual_full_cell.py`) quedó sin modificar. El único cambio dentro de rfbmodel1D fue aplicar una corrección a la malla en `submesh.py`, publicada por el curso en la lista de problemas conocidos del código (`06_problemas_conocidos.md`, sección 6.1), que arregla la conservación de la corriente en cerca de 1,5 % a 500 A/m² . Todos los resultados del README se generaron después de esta corrección. 


- **`ciclar(J, n)` (`P28_ciclado.py`).** Convierte el script de un solo ciclo en un experimento de varios ciclos encadenados: corre n ciclos seguidos de carga y descarga de 30 minutos cada uno a una corriente J fija, y el estado final de cada tramo es el inicial del siguiente, sin reiniciar la celda. El código recibido ya calculaba, para un ciclo, el flujo de agua por difusión y por arrastre y el agua ganada por el catolito. Yo lo extendí a una curva continua en el tiempo que en cada paso del solver integro el flujo que entra al catolito  para obtener el agua acumulada, y la entrego separada por mecanismo y portramo, junto con dónde termina cada tramo y cada ciclo, y el error de cierre del balance de agua de la membrana por tramo. Con esa salida construí las figuras y tablas de balance y de agua por ciclo.

- **Estrategia de reposición (`src/estrategias_agua.py`).** Recorre la curva de agua acumulada y, cada vez que el volumen del catolito se aleja de su valor inicial V₀ más que un umbral θ (1 % o 5 %), repone o retira agua hasta volver a V₀ y suma el volumen movido. Se aplica después de simular, porque el tanque del modelo no cambia de volumen. La lógica es que cuando baja el agua del tanque en cierto valor definido, se hace una reposición de agua para evitar que se quede sin. Esta agua extra que se agrega es la que después se valoriza y se calcula su costo. 

- **Verificaciones.** Comprobé que el balance de agua de la membrana cierra por tramo, que sin estrategia el resultado coincide con el script de inicio, y que con corriente cero el arrastre electro-osmótico es cero; y verifiqué a mano la fórmula del flujo en una cara (`P28_verificacion_formula.py`).

- **Corridas y tablas.** Simulé 3 ciclos para ver un ciclo en detalle (figuras de flujos por mecanismo y de agua acumulada) y 35 ciclos a 250, 500 y 1000 A/m², tomando el régimen estable desde el ciclo 10, para las tablas y la figura principal. Con el agua por ciclo, un número de ciclos simulados por día y el precio del agua (2222,52 CLP/m³; Aguas de Antofagasta, 2026), calculé el agua repuesta por día y su costo (Tabla 2). Los supuestos de la Tabla 2 son dos:
    - **Ciclos simulados por día: 9.** Un día de operación se supone como una carga y una descarga completas de 4,4 h cada una, que es la duración promedio de las baterías en Chile según Acera (Argus Media, 2026). Eso son 8,8 horas de operación. Como cada ciclo simulado dura 1 hora (30 min de carga y 30 de descarga) 8,8 horas equivalen a unos 9 ciclos simulados. Para este supuesto se asumio que el flujo de agua se mantiene constante durante 4,4 h seguidas.
  - **Precio del agua: 2222,52 CLP/m³.** Es el cargo variable de agua potable de Aguas de Antofagasta para Antofagasta, Grupo Tarifario 1 (Aguas de Antofagasta, 2026). 



## Verificación del código

Verifiqué tres cosas de lo que agregué al código recibido. Los resultados completos están en `resultados/`.

**1. El agua se conserva en la membrana.** El código recibido comprobaba el balance una sola vez, al final de un ciclo. Yo lo calculé en cada tramo de carga y descarga, para las tres corrientes y 35 ciclos: el agua que entra y sale por los bordes de la membrana debe coincidir con el cambio de agua dentro de ella. El error es menor a 1 % en los 70 tramos a 250 y 500 A/m², y en 69 de 70 a 1000 A/m². El tramo restante tiene un error de 20,67 %; no se pudo identificar la causa de este error. 

| J_Apm2 | n_tramos | tramos_error_mayor_1pct | error_balance_max_pct | error_vs_flujo_bruto_max_pct | catodo_mas_anodo_final_mL |
|---|---|---|---|---|---|
| 250 | 70 | 0 | 0.66 | 0.006956 | 0.0088 |
| 500 | 70 | 0 | 0.56 | 0.024243 | 0.0109 |
| 1000 | 70 | 1 | 20.67 | 0.213631 | 0.0156 |




**2. Mi función `ciclar` reproduce el script recibido.** El primer ciclo a 500 A/m² da el mismo resultado que `P28_inicio.py`: 

Agua neta ganada por el catolito en 1 ciclo (J=500): 5.351e-02 mol = 0.968 mL
carga (ciclo 1): error de balance de la membrana = 0.10 %
descarga (ciclo 1): error de balance de la membrana = 0.55 %

**3. La fórmula del flujo, a mano.** En una cara interior de la membrana calculé el flujo con N = −D Δλ/Δx + ζ i/(F c_f), usando los valores que da el modelo, y comprobé que coincide con el flujo que calcula el código (`tutoriales/P28_verificacion_formula.py`). 



### Cómo reproducir los resultados

**1. Instalar el entorno**

Necesitas Python 3.11 y las versiones que están en [requirements-rfb2.txt](requirements-rfb2.txt): numpy 2.4.6, scipy 1.17.1, matplotlib 3.11.2 y solve_dae 0.2.4.

```bash
conda create -n rfb2 python=3.11
conda activate rfb2
pip install -r requirements-rfb2.txt
pip install -e .
```

**2. Comandos**

Todos se corren desde la raíz del repositorio.

| Comando | Qué genera |
|---|---|
| `python tutoriales/P28_inicio.py` | `resultados/P28_ciclo_agua.png` |
| `python tutoriales/P28_resultados_n35.py` | `resultados/P28_n35_J250.npz`, `P28_n35_J500.npz`, `P28_n35_J1000.npz` |
| `python tutoriales/P28_ciclado.py` | `resultados/P28_fig1_mecanismos.png`, `resultados/P28_fig2_ciclos.png` |
| `python tutoriales/P28_tablas.py --ciclos_por_dia 9 --precio_clp_m3 2222.52` | `resultados/tabla1_balance.md`, `tabla1_por_tramo.md`, `tabla_agua_ciclo.md`, `tabla_comparacion.md`, `tabla2_dia.md` (y sus `.csv`) |
| `python tutoriales/P28_figura_principal.py` | `resultados/P28_fig_principal.png` |
| `python resultados_extra/P28_base_vs_nuevo.py` | `resultados_extra/tabla_base_vs_nuevo.md`, `resultados_extra/P28_fig_base_vs_nuevo.png` |
| `python resultados_extra/ampliado/P28_ampliado.py --extra ambos` | `resultados_extra/ampliado/tabla_ampliado_largo.md`, `P28_fig_extraA_largo.png`, `tabla_ampliado_humedad.md`, `P28_fig_extraB_humedad.png` |

**3. Orden**

1. `P28_inicio.py` (caso base) no depende de nada y no es requisito de ningún otro paso: se puede correr en cualquier momento.
2. `P28_resultados_n35.py` tampoco depende de nada más que el entorno instalado, pero es requisito de los pasos 4, 5, 6 y 7: hay que correrlo antes que esos cuatro.
3. `P28_ciclado.py` no depende de ningún otro paso: se puede correr en cualquier momento.
4. `P28_tablas.py` necesita los `.npz` del paso 2.
5. `P28_figura_principal.py` necesita los `.npz` del paso 2.
6. `P28_base_vs_nuevo.py` necesita los `.npz` del paso 2 **y** `resultados/tabla2_dia.csv` del paso 4: correrlo después de esos dos.
7. `P28_ampliado.py` necesita los `.npz` del paso 2 (no necesita el paso 4).

**4. Caso base y caso nuevo**

- **Caso base** (código recibido, sin modificar): `tutoriales/P28_inicio.py`.
- **Caso nuevo** (todo lo que agregué yo encima del código recibido): `P28_resultados_n35.py`, `P28_ciclado.py`, `P28_tablas.py`, `P28_figura_principal.py`, `P28_base_vs_nuevo.py`, `P28_ampliado.py`.

La única corrección que toqué dentro de `rfbmodel1D/` (`submesh.py`) es anterior a todos estos scripts y se aplica por igual al caso base y al caso nuevo.





# 6. Resultados y análisis

Cada resultado va con su figura o tabla, lo que se ve y lo que significa. Las figuras y tablas salen de `resultados/` y `resultados_extra/` (comandos en la sección de reproducción).

## 6.1 Qué mecanismo mueve el agua

![Agua neta por ciclo por mecanismo y volumen del catolito](resultados/P28_fig_principal.png)

**Figura 1 (panel a).** Agua que el catolito gana por ciclo en régimen estable (ciclos 10 a 35), por mecanismo y por corriente. Positivo = el catolito gana agua.

| J (A/m²) | Difusión (mL/ciclo) | Arrastre (mL/ciclo) | Neto (mL/ciclo) |
|---|---|---|---|
| 250 | -1,035 | 0,011 | 1,024 |
| 500 | -1,034 | 0,046 | 0,988 |
| 1000 | -0,980 | 0,179 | 0,800 |

Fuente: [`resultados/tabla_agua_ciclo.md`](resultados/tabla_agua_ciclo.md). En la tabla el signo positivo es hacia el ánodo, por eso la difusión sale negativa. 

**Qué se ve.** La difusión mueve cerca de 1 mL de agua por ciclo hacia el catolito, casi igual en las tres corrientes. El arrastre electro osmótico es mucho menor y crece con la corriente (de 0,01 a 0,18 mL por ciclo). El neto baja de 1,02 a 0,80 mL por ciclo al subir la corriente de 250 a 1000 A/m².

**Qué significa.** El agua llega al catolito sobre todo por difusión. El arrastre electro-osmótico  cambia de sentido con la corriente, tal como se mencionó anteriormente: en carga empuja el agua hacia el ánodo y en descarga hacia el catolito. Al subir la corriente, el arrastre le quita agua a la difusión, y por eso el neto baja. Operar a mayor corriente reduce el desbalance de agua.


## 6.2 Qué pasa dentro de un ciclo

![Flujo de agua por mecanismo en un ciclo, J = 500 A/m2](resultados/P28_fig1_mecanismos.png)

**Figura 3.** Flujo de agua por difusión y por arrastre durante un ciclo a 500 A/m² (30 min de carga y 30 de descarga). Signo positivo = hacia el ánodo. 

**Qué se ve.** En la carga el arrastre va hacia el ánodo (cerca de +6,9 mmol/m²/s) y la difusión hacia el catolito. Al pasar a descarga el arrastre cambia de signo  y la difusión baja. 

**Qué significa.**  En  la parte de carga el arrastre compite con la difusión y en la descarga ambos empujan el agua hacia el catolito. 


## 6.3 El agua se acumula ciclo a ciclo

![Agua acumulada en el catolito en los primeros ciclos](resultados/P28_fig2_ciclos.png)

**Figura 4.** Agua acumulada en el catolito en los primeros 3 ciclos para tres corrientes. (En la imagen el título dice "Fig. 2" por el nombre de la corrida original.)

| J (A/m²) | Agua ganada por ciclo, régimen estable (mL) | Diferencia respecto de 250 A/m² | Cambio de volumen del catolito a 35 ciclos, sin estrategia |
|---|---|---|---|
| 250 | 1,024 | — | +7,1 % |
| 500 | 0,988 | −3,5 % | +6,9 % |
| 1000 | 0,800 | −21,9 % | +5,6 % |

Fuentes: agua por ciclo de [`resultados/tabla_agua_ciclo.md`](resultados/tabla_agua_ciclo.md) y cambio de volumen de [`resultados_extra/tabla_base_vs_nuevo.md`](resultados_extra/tabla_base_vs_nuevo.md). La diferencia respecto de 250 A/m² es (valor − valor a 250) / valor a 250 × 100.

**Qué se ve.** Las tres curvas crecen en línea recta, pero con distinta pendiente: mientras más corriente, menos agua se acumula. Tras 3 ciclos el catolito acumula cerca de 3 mL a 250 A/m², un poco menos a 500 A/m² y cerca de 2,5 mL a 1000 A/m². En régimen estable, a 1000 A/m² gana 22 % menos agua por ciclo que a 250 A/m², y a 500 A/m² solo 4 % menos.

**Qué significa.**   A mayor corriente el arrastre electroosmótico quita más agua al catolito, y por eso la pendiente baja. Con V₀ = 0,5 L, cerca de 1 mL por ciclo equivale a 0,2 % por ciclo, y a lo largo de 35 ciclos el volumen del catolito sube entre 5,6 % y 7,1 % si no se interviene 


## 6.4 Efecto de la estrategia de reposición

**Figura 1.** Volumen del catolito (V/V₀) a 250 A/m² durante 35 ciclos, sin estrategia y con umbral de 1 % y de 5 %.

| J (A/m²) | Umbral | Reposiciones en 35 ciclos | Agua movida en 35 ciclos (mL) | Intervenciones por día |
|---|---|---|---|---|
| 250 | 1 % | 7 | 35,5 | 1,84 |
| 250 | 5 % | 1 | 25,1 | 0,37 |
| 500 | 1 % | 6 | 30,5 | 1,78 |
| 500 | 5 % | 1 | 25,4 | 0,36 |
| 1000 | 1 % | 5 | 25,6 | 1,44 |
| 1000 | 5 % | 1 | 25,4 | 0,29 |

Fuentes: reposiciones y agua movida de [`resultados/tabla_comparacion.md`](resultados/tabla_comparacion.md); intervenciones por día de [`resultados/tabla2_dia.md`](resultados/tabla2_dia.md). Sin estrategia no hay reposiciones y el volumen llega a 7,1 %, 6,9 % y 5,6 % sobre V₀ al ciclo 35 

**Qué se ve.** Sin estrategia el volumen sube en línea recta hasta cerca de 107 % de V₀ a 250 A/m². Con umbral de 1 % el volumen se corta en forma de sierra, con 7 reposiciones en 35 ciclos (una cada 5 ciclos aproximadamente). Con umbral de 5 % hay una sola reposición, hacia el ciclo 25, y después el volumen vuelve a subir.

**Qué significa.** Un umbral bajo mantiene el volumen más cerca de V₀ pero exige intervenir más seguido: a 250 A/m² son cerca de 1,8 intervenciones por día con 1 % y cerca de 0,4 con 5 %. Con 5 % el agua movida es menor porque al final de los 35 ciclos queda sin mover el agua acumulada desde la última reposición. A mayor corriente hay menos reposiciones, porque el catolito gana menos agua por ciclo , que es lo que se concluyo en el punto 6.1. 


## 6.5 Agua a reponer por día y costo

| J (A/m²) | Agua a reponer por día (mL por celda) | Agua a reponer por día (L por m² de membrana) | Costo (CLP por día por m² de membrana) |
|---|---|---|---|
| 250 | 9,2 | 3,7 | 8,2 |
| 500 | 8,9 | 3,6 | 7,9 |
| 1000 | 7,2 | 2,9 | 6,4 |

Fuente: [`resultados/tabla2_dia.md`](resultados/tabla2_dia.md). Supuestos: 9 ciclos por día y 2.222,52 CLP/m³ (Aguas de Antofagasta, 2026). El agua por día es el agua por ciclo del régimen estable por 9 ciclos. 

**Qué se ve.** El agua a reponer baja al subir la corriente: de 9,2 mL por día por celda a 250 A/m² a 7,2 mL a 1000 A/m². El costo del agua es menos de 10 CLP por día por m² de membrana en las tres corrientes.


## 6.6 Extra A: ciclos más largos (2 h por tramo)

![Agua por ciclo con tramos de 2 h y de 30 min](resultados_extra/ampliado/P28_fig_extraA_largo.png)

**Figura 5.** Agua ganada por ciclo con tramos de 2 h (6 ciclos) frente a la referencia de 30 min. El régimen estable de 2 h son los ciclos 4 a 6.

| J (A/m²) | Duración de cada tramo | Agua por ciclo (mL) | Agua por hora de operación (mL/h) | Cambio de volumen al final | Error de balance máximo |
|---|---|---|---|---|---|
| 500 | 2 h | 3,95 | 0,986 | +4,7 % (6 ciclos) | 0,58 % |
| 500 | 30 min (referencia) | 0,988 | 0,988 | +6,9 % (35 ciclos) | 0,56 % |
| 1000 | 2 h | 3,22 | 0,805 | +3,9 % (6 ciclos) | 25,4 % |
| 1000 | 30 min (referencia) | 0,800 | 0,800 | +5,6 % (35 ciclos) | 20,7 % |

Fuente: [`resultados_extra/ampliado/tabla_ampliado_largo.md`](resultados_extra/ampliado/tabla_ampliado_largo.md). El agua por hora es el agua ganada por ciclo dividida por la duración del ciclo (carga más descarga).  

**Qué se ve.** Por ciclo, el catolito gana unas 4 veces más agua con tramos de 2 h que con tramos de 30 min. Por hora de operación, el valor casi no cambia: la diferencia es −0,15 % a 500 A/m² y +0,62 % a 1000 A/m².

**Qué significa.** La diferencia por ciclo se debe solo a que cada ciclo dura 4 veces más. El agua que gana el catolito es proporcional al tiempo de operación, y la duración de cada tramo cambia poco esa tasa.



## 6.7 Extra B: humedad del hidrógeno del canal

![Agua por ciclo según la humedad del H2](resultados_extra/ampliado/P28_fig_extraB_humedad.png)

**Figura 6.** Agua ganada por ciclo a 500 A/m² con humedad relativa del H₂ de 1 (caso normal), 0,8 y 0,5, con 12 ciclos y tramos de 30 min. Tabla: [`tabla_ampliado_humedad.md`](resultados_extra/ampliado/tabla_ampliado_humedad.md).

**Qué se ve.** Con RH = 1 el catolito gana 0,988 mL por ciclo. Con RH = 0,8 pierde 0,902 mL por ciclo y con RH = 0,5 pierde 1,663 mL. Después de 12 ciclos el volumen del catolito cambia −2,2 % (RH = 0,8) y −4,0 % (RH = 0,5). La difusión cambia de signo (de −1,034 a +0,877 y +1,639 mL), y el arrastre baja a cerca de la mitad (0,025 y 0,024 mL, contra 0,046).

**Qué significa.** El sentido del desbalance de agua depende de la humedad del hidrógeno. Con gas saturado el catolito gana agua; con gas más seco, el catolito la pierde. 

## Análisis de resultados

**Objetivo 1: separar difusión y arrastre.** En régimen estable, la difusión lleva cerca de 1 mL de agua por ciclo hacia el catolito , mientras que el arrastre electro-osmótico neto se la lleva hacia el lado del hidrógeno, y lo hace cada vez más al subir la corriente: 0,011, 0,046 y 0,179 mL por ciclo a 250, 500 y 1000 A/m². Esto es coherente con el modelo, en que el arrastre es proporcional a la corriente y la difusión no. Por tramo, a 250 A/m² domina la difusión en la carga y en la descarga; a 500 A/m² domina en la carga pero en la descarga domina el arrastre; y a 1000 A/m² domina el arrastre en ambos tramos. 
**Objetivo 2: acumular el agua y expresarla como volumen.** El catolito gana 1,02, 0,99 y 0,80 mL por ciclo a 250, 500 y 1000 A/m². Al acumularse durante 35 ciclos, esto equivale a 35,6, 34,4 y 28,1 mL, es decir, 7,1 %, 6,9 % y 5,6 % del volumen inicial de 0,5 L si no se interviene. Al subir la corriente el catolito gana menos agua, porque el arrastre, que quita agua, crece y la difusión casi no cambia.

**Objetivo 3: estrategia de reposición y efecto de la corriente.** Con un umbral de 1 % hay que reponer 5 a 7 veces en 35 ciclos (1,4 a 1,8 veces por día con 9 ciclos al día), y con uno de 5 %, una sola vez (0,3 a 0,4 por día). El agua repuesta por día es de 9,2, 8,9 y 7,2 mL por celda a 250, 500 y 1000 A/m².




# 7. Conclusiones



Se cumplieron los tres objetivos: El trabajo permitió separar el flujo de agua de la membrana en difusión y arrastre electro-osmótico, con un balance de agua que cierra con error menor a 1 % en casi todos los tramos. También, se puso mostrar la acumulacion de agua que gana el catolito en 35 ciclos expresarla como parte del volumen: entre 0,80 y 1,02 mL por ciclo, que equivalen a un aumento de 5,6 % a 7,1 % del volumen inicial si no se interviene. Por último, tambien se evaluo la reposición por umbral y el efecto de la corriente: un umbral de 1 % exige entre 5 y 7 reposiciones en 35 ciclos, uno de 5 %, una sola, y el agua repuesta es de 7,2 a 9,2 mL por día por celda.

De esto se puso concluir queun solo ciclo no basta para describir el agua en una HVRFB. El agua que cruza la membrana en cada ciclo es poca, pero se acumula ciclo tras ciclo, y el modelo de un ciclo no la ve: el primer ciclo se parece al régimen estable a 250 y 500 A/m² (diferencia de 2 %), pero a 1000 A/m² la sobrestima en 11 %. La difusión aporta cerca de 1 mL de agua por ciclo al catolito casi sin depender de la corriente, mientras que el arrastre electro-osmótico se la quita y crece con ella, por lo que al subir la corriente el catolito gana menos agua y hay menos que reponer.

Como limitaciones de este modelo la más importante es que el modelo mantiene constante el volumen del tanque y el agua que cruza la membrana no cambia su volumen ni sus concentraciones; por eso el desbalance y la estrategia de reposición se evalúan después de simular, y los resultados no incluyen la dilución del electrolito. El balance de agua no cierra en un tramo (la primera carga a 1000 A/m², con 20,67 %).

- **Trabajo futuro:** hacer que el volumen del tanque cambie con el agua que cruza la membrana y que eso modifique las concentraciones, para que la reposición se simule dentro del modelo y no a posterior y probar otras estrategias de reposición y otras corrientes y duraciones de ciclo. 




# 8. Bibliografía

Aguas de Antofagasta. (2026). *Transparencia: tarifas vigentes, Grupo Tarifario 1, Antofagasta* [Sitio web]. https://wwwprod.aguasantofagasta.cl/nosotros/transparencia/ 

Argus Media. (2026, 6 de noviembre). *Chile energy storage soars despite profit worries*. https://www.argusmedia.com/en/news-and-insights/latest-market-news/2901616-chile-energy-storage-soars-despite-profit-worries 

Barros, J., Huerta, F., & Pino-Muñoz, C. A. (2026a). *Dynamic water transport and the impact of membrane structural changes in H2-X flow batteries* [Manuscrito enviado a publicación]. Elsevier.


Barros, J., Huerta, F. A. L., & Pino-Muñoz, C. A. (2026b). *Rfbmodel-1D* (v1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.22274872

Chinannai, M. F., & Ju, H. (2022). Effects of water transport on performance behaviors of hydrogen bromine redox flow batteries. *Journal of Energy Storage, 49*, 104151. https://doi.org/10.1016/j.est.2022.104151

Vicente, A. de. (2026, 21 de enero). *Vertimiento de energías renovables llegó a 6.205 GWh en 2025 y BESS contuvo el alza*. Reporte Minero. https://www.reporteminero.cl/noticia/noticias/2026/01/vertimiento-renovables-chile-2025

Knehr, K. W., Agar, E., Dennison, C. R., Kalidindi, A. R., & Kumbur, E. C. (2012). A transient vanadium flow battery model incorporating vanadium crossover and water transport through the membrane. *Journal of The Electrochemical Society, 159*(9), A1446–A1459. https://doi.org/10.1149/2.017209jes

Ortiz-Alfaro, L. J., Pino-Muñoz, C. A., Pérez-Correa, J. R., Brandon, N. P., & Huerta, F. (2026). Optimising conversion and pressure drop in a porous flow-by reactor relevant to redox flow batteries. *Chemical Engineering Science, 338*, 124746. https://doi.org/10.1016/j.ces.2026.124746

Perlini, L., Toja, F., Cecchetti, M., Casalegno, A., & Zago, M. (2026). Experimental and modelling analyses of electrolytes volume variation in vanadium redox flow batteries: Insight into water osmosis through the membrane. *Journal of Energy Storage, 153*(Part A), 120788. https://doi.org/10.1016/j.est.2026.120788

Rubio-Garcia, J., Cui, J., Parra-Puerto, A., & Kucernak, A. (2020). Hydrogen/vanadium hybrid redox flow battery with enhanced electrolyte concentration. *Energy Storage Materials, 31*, 1–10. https://doi.org/10.1016/j.ensm.2020.05.031

Ye, M., Pino-Muñoz, C. A., Cannon, C. G., Sun, Y., Kucernak, A. R., Klusener, P. A. A., & Brandon, N. P. (2025). Understanding H2-X redox flow battery performance through modeling and design of experiments. *Journal of Energy Storage, 132*, 117765. https://doi.org/10.1016/j.est.2025.117765

Yufit, V., Hale, B., Matian, M., Mazur, P., & Brandon, N. P. (2013). Development of a regenerative hydrogen-vanadium fuel cell for energy storage applications. *Journal of The Electrochemical Society, 160*(6), A856–A861. https://doi.org/10.1149/2.086306jes



# 9. Declaración IA
Cloude Code 

## 1. Codigo 
Se uso clode code   y se fue haceindo paso por paso según los pasos recomendados para cumplir los objetivos. Se usó en modo automatico, por lo que la herramienta modificó directamente el código. 

## 2. metodos numerricos
- prompt : ahora que el codigo esta listo necesito entender como se hizo. Solo lee, no modifiques ni crees archivos nuevos ni toques los resultados. tengo que hacer la epxlicacion de motodos numeroicos que incluye decribir como se resuelve cada ecuacion, detallar como se implemento numericamente la modificacion y si geneor problemas de estabilidad o presicion. me puedes decir que problemas de estabilidad o precision aparecieron en la ejecucion del codigo y como se resolvieron las ecuaciones princiapales . no modifiques nada del codigo.
respuesta:  
eí el código del solver, la malla y el residuo del DAE (sin tocar nada). Esto es lo que encontré, con cita de archivo:línea en cada punto.

1. Qué tipo de problema es y cómo se resuelve en el tiempo

El modelo no es un sistema de EDOs explícito: es un DAE implícito de índice 1, de la forma F(t, y, ẏ) = 0 (rfbmodel1D/cells/DAE/dae_residual_full_cell.py:5, función dae_residual_full_cell). Cada fila de ese residuo F es, o bien una ecuación diferencial (tiene un término con yp/du_view), o bien una restricción algebraica (no depende de yp); por ejemplo el potencial iónico de la membrana (filas 463-465) no tiene término du, mientras que λ (fila 367) sí.

Se integra con el paquete externo solve_dae (método BDF), invocado en tutoriales/iiq3843_utils.py:111: solve_dae(cell.dae_residual_full_cell, (0,t_final), y0, yp0, method="BDF", atol=tolerancias(cell), rtol=rtol). Leí el código fuente instalado del paquete (solve_dae/integrate/_dae/bdf.py y base.py) y confirmé:

Cada paso de BDF resuelve un sistema no lineal con Newton, con un máximo fijo de 4 iteraciones (NEWTON_MAXITER=4, bdf.py:8); si no converge, el paso se rechaza y se reduce el tamaño de paso/orden (control adaptativo estándar).
Como integrar() no le pasa jac ni jac_sparsity al solver (ver la llamada de arriba), el solver construye en cada actualización dos Jacobianos densos por diferencias finitas (Jy=∂F/∂y, Jyp=∂F/∂ẏ, vía num_jac, base.py:280-298), sin aprovechar ninguna dispersión. Con NC=100/NM=60 eso es un sistema de 733 variables, es decir un Jacobiano denso de ~733×733 recalculado por diferencias finitas cuando hace falta. Esto es consistente con por qué el costo no escala linealmente con el tiempo de tramo: hay un módulo (rfbmodel1D/cells/methods/jac_matrix.py) pensado para construir un patrón de dispersión y acelerar esto, pero confirmé (ya en una sesión anterior) que nunca se llama desde ciclar/integrar/construir_celda — quedó sin conectar.
No hubo ninguna fun(...).success == False reportada en ninguna corrida de este proyecto (Pasos 6-8, Extra A, Extra B): integrar() imprime una advertencia explícita si solve_dae no converge (iiq3843_utils.py:112-113) y esa advertencia nunca apareció en los logs que generamos.
2. Cómo se obtiene el estado inicial consistente (y el re-arranque de cada tramo)

Un DAE de índice 1 necesita (y0, ẏ0) que satisfagan F=0 exactamente, no un estado arbitrario. Eso se resuelve en dos pasos, con scipy.optimize.fsolve (método de Powell, no Newton puro), en rfbmodel1D/cells/methods/initialize_dae_state.py:

solve_algebraic (líneas 96-139): fija las variables diferenciales y resuelve solo las algebraicas (Phi_el y Phi_io del cátodo, Phi_io de la membrana, η del ACL, la condición de borde de H⁺ en la interfaz) para que esas filas del residuo den cero.
solve_differential (líneas 141-173): con y ya consistente, resuelve las derivadas ẏ de las filas diferenciales (tanque, especies del cátodo, λ de la membrana, ánodo/AGDL salvo η).

Esto mismo se reutiliza cada vez que cambiar_operacion (iiq3843_utils.py:73-83) cambia la corriente entre carga y descarga dentro de ciclar(): no se reinicia la celda, se re-resuelve la consistencia algebraica/diferencial con el nuevo valor de corriente como condición de borde, y se sigue integrando desde ahí.

3. Discretización espacial de las ecuaciones principales

Volúmenes finitos 1D en cátodo y membrana (ánodo/AGDL son 0D, "lumped"). La malla se arma en rfbmodel1D/meshes/grid_creation/submesh.py y fv_mesh.py. Por defecto (rfbmodel1D/parameters/params.py:148-152): membrana uniforme (Uniform_M=True), cátodo NO uniforme (Uniform_C=False).

Ecuación de agua en la membrana (el centro de tu proyecto), membrane_residual, dae_residual_full_cell.py:328-466:

Nodo interior: dλ/dt · Δx_i + (N_{cara_e} - N_{cara_w}) = 0 (línea 367), con flujo de cara N = -D(λ̄)·(λ_{i+1}-λ_i)/Δx_cara + ζ(λ)·i_io/(F·c_f) (líneas 364-365): el primer término es difusión Fickiana (diferencia central, D evaluada en el promedio de los dos nodos vecinos), el segundo es el arrastre electro-osmótico (EOD). El lado del arrastre usa upwind según el signo de i_io (líneas 351-356): el coeficiente ζ(λ) se evalúa del lado "de donde viene" el arrastre, no centrado.
Los bordes (cátodo en nodo 0, ánodo en nodo N-1) no son Dirichlet directos sobre λ: son condiciones cinéticas de sorción/desorción, N = k_eff · (λ_eq - λ_borde) (líneas 395-428), donde λ_eq sale de la actividad de agua vía isotermas de sorción (return_lambda_eq/return_lambda_cath_eq).
Esta ecuación no usa el operador de malla submesh.D: los flujos de cara se calculan a mano con dx_face_m.

Potencial iónico de la membrana (filas 463-465): ecuación algebraica (sin du), divergencia de corriente iónica con conductividad de cara calculada como media armónica (línea 440) — técnica estándar de FVM para que la cara no "vea" una conductividad irreal cuando los dos nodos vecinos son muy distintos.

Potencial electrónico del cátodo (línea 269, cathode_residual): -σ_el · Div @ Phi_el - b_BC + j_n·dx = 0, donde Div = self._Div_ca = self.mesh.cathode_mesh.D / thickness (cell.py:90) — aquí sí se usa el operador de malla de submesh.py.

4. La modificación tuya (submesh.py) y su efecto numérico

El archivo tiene dos operadores de divergencia por FVM: uno para malla uniforme (build_diffusion_operator, líneas 31-42) y otro para no uniforme (build_diffusion_non_uniform_operator, líneas 44-63). Como el cátodo usa Uniform_C=False por defecto, el operador no-uniforme es el que de verdad corre en cada ejecución.

El bug (ya documentado en el propio código, líneas 52-54): dx_faces se calculaba con el ancho de celda en vez de la distancia centro-a-centro (self.x_grid[1:]-self.x_grid[:-1]), mientras que las filas de borde de esa misma ecuación sí usaban distancias centro-a-centro — la inconsistencia rompía la conservación de carga en ~1.5% a 500 A/m². Esto afecta directamente al potencial electrónico del cátodo (línea 269). No afecta directamente la ecuación de agua (que no usa ese operador), pero sí indirectamente: la restricción algebraica de acoplamiento (coupling_residual, línea 631: N_H_ca - i_io/F = 0) fija i_io a partir del flujo de protones en la interfaz cátodo-membrana, que depende del campo Phi_el del cátodo — así que un error de 1.5% en esa ecuación se propagaba al término de arrastre electro-osmótico de tu ecuación de agua, aunque la discretización espacial de λ en sí nunca estuvo rota.

(El otro bug del mismo archivo, el factor *n_x faltante en build_diffusion_operator, líneas 35/42, solo aplica si Uniform_C=True — que no es el valor por defecto, así que no se ejercita en ninguna corrida de este proyecto.)

5. Problemas de estabilidad/precisión que efectivamente aparecieron
Error de balance inflado cuando ΔW≈0 (p. ej. J=1000, ciclo 1, tramo de carga: 20.67% en 30 min; 25.38% en el Extra A de 2h — verificado tramo por tramo, en ambos casos es exactamente ese tramo). No es un problema de convergencia del solver: la métrica |ΔW - ∫N dt| / |ΔW| se dispara cuando el denominador (ΔW) es casi cero, aunque el numerador sea pequeño en términos absolutos. Se abordó agregando una métrica alternativa relativa al flujo bruto (err_flujo en tabla_por_tramo, balance_diff_abs/balance_flujo_bruto en ciclar()), que en ese mismo tramo se mantiene baja.
No determinismo entre entornos (~0.13% de diferencia en agua acumulada entre dos máquinas/sesiones, perfectamente reproducible dentro de una misma sesión). Se descartó aleatoriedad en el camino de ejecución real (sin semillas activas). Como el Jacobiano es denso y se factoriza con LAPACK (lu_factor/lu_solve, base.py:240-246 — ruta densa, no dispersa, porque no se pasa jac_sparsity), la hipótesis (no comprobada al 100%) es sensibilidad al número de hilos de BLAS/OpenBLAS en esa factorización/multiplicación densa.
Advertencia ya documentada en el propio código (iiq3843_utils.py:101-104): integrar los flujos de agua sobre la salida interpolada del solver (n_salidas) en vez de sobre los pasos propios introduce ~8% de error, contra ~0.01% usando los pasos nativos — por eso ciclar() nunca usa n_salidas para esto.
Ningún fallo de convergencia de Newton/BDF observado: en ninguna de las corridas hechas en este proyecto (Pasos 6-8, Extra A de 2h, Extra B de humedad) apareció la advertencia de solve_dae no terminó con éxito.
Suavizados deliberados contra discontinuidades (no un problema sino una prevención, visible en el propio código recibido): las conmutaciones físicas discretas (sorción↔desorción, saturado↔no saturado) están implementadas con blends tanh (líneas 403-404, 421-427) y una rampa tipo softplus muy pronunciada (logaddexp, β=100000, línea 386) en vez de un if duro — de hecho el if/else original quedó comentado en el mismo archivo (líneas 406-411) como evidencia de que se reemplazó a propósito. Un if duro ahí rompería la diferenciabilidad que Newton necesita para el Jacobiano por diferencias finitas, cerca del punto de conmutación.

- para que se usó: lo usé para entnder de que manera cloude code generó los parches al código inical y de que forma se resolveron las ecuaciones para lograr los resultdos. También para verificar si hubo problemas de estabilidad y precisión durante la ejecución. 

- archivos o secciones afectadas: a partir de esta respuesta redacte con mis palabras la sección de métodos numéricos.

- Como verifique el resultado: Verifiqué que las ecuaciones mencionadas estuvieran en mi modelo matematico para verificar que las ecuaciones que me epxlicaba eran las relevantes para mi modelo. 

## 3. pasos para ejecutar código

prompt: Solo lee, no modifiques ni crees archivos, y no ejecutes nada.

Voy a subir el link de este repositorio y una persona que no conoce mi proyecto lo va a leer para reproducir mis resultados. Imagina que eres esa persona y solo tienes el repositorio.

Mi README muestra estos resultados:
- resultados/P28_fig_principal.png y resultados/tabla_agua_ciclo.md
- resultados/P28_fig1_mecanismos.png
- resultados/P28_fig2_ciclos.png y resultados_extra/tabla_base_vs_nuevo.md
- resultados/tabla_comparacion.md y resultados/tabla2_dia.md
- resultados_extra/ampliado/P28_fig_extraA_largo.png y tabla_ampliado_largo.md
- resultados_extra/ampliado/P28_fig_extraB_humedad.png y tabla_ampliado_humedad.md
- resultados_extra/P28_fig_base_vs_nuevo.png
- resultados/tabla1_balance.md y resultados/tabla1_por_tramo.md

Dame el paso a paso para reproducir TODOS esos resultados, partiendo de cero:
1. Cómo instalar el entorno (versión de Python y librerías, de dónde salen las versiones).
2. Qué scripts correr, en qué orden, con qué comando exacto desde la raíz.
3. Para cada resultado de la lista: qué comando lo genera y cuánto tarda aproximadamente. Si alguno no lo genera ningún script, dímelo.
4. Qué comandos son del caso base (código recibido sin modificar) y cuáles del caso nuevo.

Después dime con archivo y línea cualquier cosa que impida reproducirlo o que sea confusa: rutas que no existen, archivos que faltan en el repo, scripts que dependen de otro que no se menciona, versiones que no coinciden, o parámetros escritos a mano.

## respuesta: ### Cómo reproducir los resultados

**1. Instalar el entorno**

Necesitas Python 3.11 y las versiones que están en [requirements-rfb2.txt](requirements-rfb2.txt): numpy 2.4.6, scipy 1.17.1, matplotlib 3.11.2 y solve_dae 0.2.4.

```bash
conda create -n rfb2 python=3.11
conda activate rfb2
pip install -r requirements-rfb2.txt
pip install -e .
```

**2. Comandos**

Todos se corren desde la raíz del repositorio.

| Comando | Qué genera |
|---|---|
| `python tutoriales/P28_inicio.py` | `resultados/P28_ciclo_agua.png` |
| `python tutoriales/P28_resultados_n35.py` | `resultados/P28_n35_J250.npz`, `P28_n35_J500.npz`, `P28_n35_J1000.npz` |
| `python tutoriales/P28_ciclado.py` | `resultados/P28_fig1_mecanismos.png`, `resultados/P28_fig2_ciclos.png` |
| `python tutoriales/P28_tablas.py --ciclos_por_dia 9 --precio_clp_m3 2222.52` | `resultados/tabla1_balance.md`, `tabla1_por_tramo.md`, `tabla_agua_ciclo.md`, `tabla_comparacion.md`, `tabla2_dia.md` (y sus `.csv`) |
| `python tutoriales/P28_figura_principal.py` | `resultados/P28_fig_principal.png` |
| `python resultados_extra/P28_base_vs_nuevo.py` | `resultados_extra/tabla_base_vs_nuevo.md`, `resultados_extra/P28_fig_base_vs_nuevo.png` |
| `python resultados_extra/ampliado/P28_ampliado.py --extra ambos` | `resultados_extra/ampliado/tabla_ampliado_largo.md`, `P28_fig_extraA_largo.png`, `tabla_ampliado_humedad.md`, `P28_fig_extraB_humedad.png` |

**3. Orden**

1. `P28_inicio.py` (caso base) no depende de nada y no es requisito de ningún otro paso: se puede correr en cualquier momento.
2. `P28_resultados_n35.py` tampoco depende de nada más que el entorno instalado, pero es requisito de los pasos 4, 5, 6 y 7: hay que correrlo antes que esos cuatro.
3. `P28_ciclado.py` no depende de ningún otro paso: se puede correr en cualquier momento.
4. `P28_tablas.py` necesita los `.npz` del paso 2.
5. `P28_figura_principal.py` necesita los `.npz` del paso 2.
6. `P28_base_vs_nuevo.py` necesita los `.npz` del paso 2 **y** `resultados/tabla2_dia.csv` del paso 4: correrlo después de esos dos.
7. `P28_ampliado.py` necesita los `.npz` del paso 2 (no necesita el paso 4).

**4. Caso base y caso nuevo**

- **Caso base** (código recibido, sin modificar): `tutoriales/P28_inicio.py`.

- **Caso nuevo** (todo lo que agregué yo encima del código recibido): `P28_resultados_n35.py`, `P28_ciclado.py`, `P28_tablas.py`, `P28_figura_principal.py`, `P28_base_vs_nuevo.py`, `P28_ampliado.py`.

La única corrección que toqué dentro de `rfbmodel1D/` (`submesh.py`) es anterior a todos estos scripts y se aplica por igual al caso base y al caso nuevo.

## archivos o secciones afectadas: 
esta seccion se pegó en la parte de indicar como ejecutar el caso base en la seccion de reproducibilidad y verificación. 

## como verifiqué el resultado:
verifique que todos los archivos del paso a paso existieran, tuvieran el mismo nombre y fueran relevantes para mis resultados. 


## Reflexión sobre el uso de la IA en el paso a paso para reproducir los resultados

Para el paso a paso le pedí a Claude Code que leyera mi repositorio como si fuera una persona que no conoce mi proyecto y que solo tuviera el link. Le pedí que no ejecutara ni modificara nada. Este uso me sirvió mucho, más que cualquier otro, porque yo ya conocía mi código y no veía lo que le faltaba a alguien que llega desde cero.

Lo que encontró y me sirvió. Detectó problemas que yo no había visto y que habrían impedido reproducir mis resultados:
- La carpeta `resultados_extra/` no estaba en git, por lo que quien clonara el repositorio no tendría esos scripts ni sus tablas.

- Había dependencias de orden que no explicaba: `P28_base_vs_nuevo.py` necesita los resultados de `P28_tablas.py`, y casi todo necesita los `.npz` de `P28_resultados_n35.py`.

- Un script de verificación de la figura principal tenía valores de referencia antiguos escritos a mano, por lo que imprime un aviso de "valores fuera de tolerancia" a 1000 A/m² aunque la figura esté bien.
- Las corridas pueden diferir cerca de 0,1 a 0,2 % entre máquinas.

Con esto corregí el README y agregué advertencias para quien reproduzca. No cambié el código de los scripts.



**Qué aprendí.* Pedirle a la IA que actúe como alguien externo es una buena forma de revisar la reproducibilidad. Pero la IA no sabe qué archivos están realmente en mi repositorio ni qué comandos corrí, así que tengo que comprobar cada afirmación en el repositorio antes de aceptarla. Reproducir con otra persona o en un clon limpio sigue siendo la prueba definitiva, y me habría gustado tener más tiempo para hacerla completa.


# Reflexión declaracion IA


Usé Claude Code para hacer el código y verificarlo, siguiendo los pasos recomendados. Como en modo automático modificaba el código directamente, revisé lo que cambiaba y corrí los resultados para comprobar que tuvieran sentido.

Para los métodos numéricos me sirvió, pero me explicó mucho más específico de lo que yo quería, con líneas de código y detalles del solver que no necesitaba para mi explicación. Por eso redacté la sección con mis palabras y dejé solo lo que podía entender y comprobar en el código.

Para el paso a paso para ejecutar el código me sirvió mucho. Me ayudó a ver qué comandos faltaban en mi README y qué figuras no iban a llegar al repositorio. Me recordó hacer los commits que me faltaban.






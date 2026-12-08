# iiq3843-hvrfb-agua
Modelamiento 1D transiente del transporte de agua en HVRFB

# transporte transiente de agua en celdas HVFRB

- poner figura pinrcipal  de resultado
- describir figura de resultado principal

# 1. Tecnología e impacto en la transición energética

La bateria de flujo redox híbrida hidrógeno-vanadio HVRFB almacena energía eléctrica como energía química y la devuelve como electricidad cuando se necesita (Ye et al, 2025). Esta compuesta por una celda separada en dos por una membrana selectiva a protones (Barros et al, 2026). En un lado, hay un electrodo con catalizador por donde circula hidrogeno gaseoso y en el otro lado hay un electrodo de carbono por donde se bombea una solución acuosa de vanadio (VO^2+/VO2^+) desde un tanque externo (Ye et al., 2025). Ambos electrodos estan conectado por un circuito eléctrico externo por donde circulan electrones. 

La batería funciona con ciclos de carga y descarga. Siguiendo la convención de Ye et al (2025), el electrodo de hidrógeno se denomina ánodo (lado negativo) y el de vanadio se denomina cátodo (lado positivo). Durante la descarga, el H2 almacenado se oxida en el ánodo y libera protones y electrones. Los protones atraviesan la membrana y los electrones viajan por el circuito externo generando corriente eléctrica. Ambos llegan al lado del cátodo, donde el V(V) se reduce a V(IV). Durante la carga, una fuente externa invierte el proceso: el V(IV) se oxida a V(V) en el cátodo, y los protones cruzan la membrana hacia el ánodo, donde se reducen a H2 que es guardado en un tanque externo. (Yufit et al, 2013; Ye et al, 2025).

Esta bateria usa el mismo par de vanadio que la bateria de vanadio convencional, pero solo en un lado; lo que reduce a la mitad el electrolito de vanadio y esto reduce la dependencia del precio de este metal (Yufit et al, 2013). Además, las reacciones del hidrógeno son rápidas (Yufit et al., 2013; Ye et al.,2025), y al tener un lado gaseoso y el otro líquido, lo que cruza la membrana hacia la otra semicelda se separa con facilidad (Ye et al, 2025).

La naturaleza intermitende de las energías renovables representa un desafío crítico para la estabilidad de la red, lo que hace esencial el almacenamiento electroquímico de energía (Ortiz-Alfaro et al., 2026). La energía solar, por ejemplo, solo se produce durante el día por lo que para poder aprovecharla al máximo se necesita almacenar de una forma eficiente y lograr usarla en horas en las que no hay sol.

Al ser una batería de flujo, la HVRFB tiene una característica clave: la cantidad de energía que puede guardar depende del volumen de los tanques y de la concentración del electrolito, mientras que la potencia depende delárea de los electrodos, por lo que ambas se pueden aumentar por separado (Ortiz-Alfaro et al., 2026). Esto hace que sea útil para almacenar energía por varias horas, una necesidad cada vez más importante en la transición energética. 

Este desafío es especialmente visible en el norte de Chile. En 2025 se vertieron 6.205 Gwh de energía renovable en el país, con un 48,3% del vertimiento en la región de Antofagasta y un 28,4% en la de Atacama sumando un 76,7% entre ambas (de Vicente, 2026). Para aprovechar ese excedente, la capacidad de baterías en operación, pruebas o construcción pasó de 84 MW en 2023 a 11,2 GW. Hoy estas baterías abastecen el 80% de la demanda "punta" , de 18:00 a 22:00 h frente a un 1% en 2023, y en 2026 han desplazado 2,3 TWh de generación térmica (Russel, 2026). Por esto, el almacenamiento se considera de vital importancia para cumplir las metas de Chile de un 80% de electricidad renovable al 2030 y un 100% al 2050 (Russell, 2026). Las celdas HVRFB son una de las tecnologías que podrían contribuir a cumplir estas metas. Uno de sus desafíos es el manejo de agua en la celda, que es el problema que aborda el proyecto. 

# 2. Brecha, modificacion e impacto en la transición energética
- pq el agua es un problema
-brecha encontrada en literatura
-lo que modifique y agregue al codigo
- resultado principal codigo

# 3. Estructura repositorio
- decir que partes del codigo fueron modificadas
-donde esta modelo.md

# 4. Verificación código 

# 5. resultados
- que pasa con el agua en las simulaciones
- cambios segun J
- caso base vs caso nuevo


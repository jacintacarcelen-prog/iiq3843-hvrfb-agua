
# Esquema físico

![Esquema físico del transporte de agua en la celda HVRFB](resultados/esquema_fisico.png)


**Tanque y catolito**

- `V_T`: volumen del electrolito en el tanque (m³), constante en la simulación
- `c_V4`, `c_V5`, `c_H`, `c_HSO4`: concentraciones de V⁴⁺, V⁵⁺, H⁺ y HSO₄⁻ en el tanque (mol/m³)
- `u_ip`: velocidad del electrolito (m/s)
- `SOC`: estado de carga
- `a_w`: actividad de agua del catolito
- `λ_eq,cat`: contenido de agua de la membrana en equilibrio con el catolito

**Membrana**

- `x`: coordenada, positiva hacia el ánodo (m)
- `L_m`: espesor de la membrana (127 µm)
- `λ`: moléculas de agua por grupo sulfónico de la membrana
- `i_io`: densidad de corriente iónica en la membrana (A/m²)
- `N_cat` flujo de agua entre el catolito y la membrna (mol/(m²·s))
- `N_dif`: flujo de agua por difusión de λ (mol/(m²·s))
- `N_eod`: flujo de agua por arrastre electroosmótico (mol/(m²·s))
- `N_an`: flujo de agua entre la membrana y el lado H₂ (mol/(m²·s))

**Lado H₂**

- `ACL`: capa catalítica
- `AGDL`: capa difusora de gas
- `c_vw`, `c_H2`: concentración de vapor de agua y de H₂ (mol/m³)
- `s`: saturación de agua líquida
- `k_cond`, `k_evap`: constantes de condensación y de evaporación
- `p_cap`: presión capilar (Pa)
- `RH`, `s_r`, `p_liq`, `c_H2` del canal: condiciones fijas del canal (RH = 1, s_r = 0, p_liq = 103 000 Pa, c_H2 = 42 mol/m³)


En el esquema, las flechas representan el transporte de agua a través de la membrana. Durante la descarga, el flujo neto de agua va siempre hacia el cátodo. En la carga, también va hacia el cátodo a baja densidad de corriente, y solo se invierte hacia el ánodo a alta densidad de corriente (Barros et al., 2026a). Por eso, a medida que se repiten los ciclos de carga y descarga, cabe esperar que el agua se acumule en el catolito, mientras el lado del hidrógeno cada vez pierde más agua. (Barros et al., 2026a). Para entender cuándo domina cada efecto, hay que ver cómo se mueve el agua dentro de la membrana. 



# Descripción modelo físico

La membrana absorbe agua, y su grado de hidratación se expresa como el contenido de agua λ,  numero que muestra la cantidad  de moléculas de agua por grupo de ácido sulfónico. El agua se mueve dentro de ella por dos mecanismos. El primero es la difusión: el agua va desde donde λ es mayor hacia donde es menor, con una difusividad que cambia fuertemente con λ. En una HVRFB con un catolito concentrado y un ánodo alimentado con 100 % de humedad relativa, el contenido de agua de equilibrio es menor del lado del cátodo que del ánodo (λ_eq,cat < λ_eq,an), por lo que el agua tiende a difundir hacia el cátodo (Barros et al., 2026a).Esto significa, que tanto en la carga como en la descarga el agua que se mueve por difusión lo hace en esta dirección. El segundo mecanismo es el arrastre electro osmótico el cual se refiere a que los protones arrastran moléculas de agua al cruzar la membrana, siendo entonces este flujo de agua  proporcional a la densidad de corriente con un coeficiente que depende del contenido de agua y de la temperatura. A diferencia de la difusión, el sentido del arrastre depende de si la celda carga o descarga: en la descarga lleva agua desde el ánodo hacia el cátodo, y en la carga, hacia el ánodo, porque sigue a los protones y su flujo cambia de dirección según si se está cargando o descargando. El sentido neto del flujo de agua lo decide el mecanismo que domine en cada momento, y es este balance, ciclo tras ciclo, el que determina cuánta agua se acumula en el catolito.

Para estudiar este balance se usa el modelo de Barros et al. (2026), un modelo transiente 1-D/0-D de una celda H₂–vanadio. El modelo calcula el cátodo poroso, por donde circula el catolito, y la membrana punto por punto a lo largo de su espesor (1-D). En cambio, la capa catalítica del ánodo (ACL), la capa de difusión de gas del ánodo (AGDL) y el tanque de vanadio se describen con un valor por variable (0-D). Así, el sistema queda dividido en las zonas que muestra el esquema: tanque, catolito, membrana, ACL, AGDL y canal de hidrógeno. La celda tiene un área de 25 cm² y una membrana Nafion 115 , con parámetros tomados de la celda experimental de Ye et al. (2025). El modelo desprecia cualquier cambio en el volumen del catolito (Barros et al., 2026a). En este proyecto, la celda se opera en ciclos de carga y descarga galvanostáticos a densidades de corriente de 250, 500 y 1000 A m⁻² y a 32 °C (Temperatura constante). 

En los bordes, la membrana intercambia agua con el catolito por un lado y con el lado del hidrógeno por el otro, tal como se muestra con las flechas en el esquema. En la interfaz con el catolito, el flujo de agua es proporcional a la diferencia entre el contenido de agua de la membrana (λ) y su valor de equilibrio con el catolito, si λ está bajo el equilibrio, la membrana absorbe agua, y si está sobre él, la libera. La actividad del agua del catolito, que fija este equilibrio,  depende del estado de carga y de la temperatura (Barros et al., 2026). En el lado del hidrógeno la membrana intercambia agua al mismo tiempo con el vapor y con el agua líquida de la capa catalítica. En este caso la actividad del agua depende de la humedad relativa y la saturción de líquido  (Barros et al., 2026). 

Del otro lado de la membrana, la capa catalítica (ACL) y la capa de difusión de gas (AGDL) del ánodo se modelan como dos bloques, cada uno con un solo valor por variable (0-D) (Barros et al., 2026a). En ellos el agua está como vapor y como líquido, y pasa de una fase a otra por condensación y evaporación. El canal de hidrógeno se usa con condiciones fijas, con humedad relativa de 100 % y sin agua líquida (Barros et al., 2026a). Lo que ocurre en estas capas es importnte para  las condiciones en el borde de la membrana del lado del hidrógeno por que a partir de esto se puede obtener cuánta agua intercambia la membrana con ese lado.


**Supuestos del modelo**

- Volumen del tanque constante
- Temperatura constante: La celda se mantiene a 32 °C y no se resuelve un balance de energía
- Caudal constante: El electrolito circula por el electrodo a una velocidad fija.
- Agua en la membrana solo por difusión y arrastre electroosmótico: No se considera flujo por diferencia de presión a través de la membrana.

**Supuestos de datos**

- Ciclos por día: 9. Supuesto : según Argus Media (2026), la duración promedio de los sistemas de baterías en Chile es de 4,4 h, lo que da unas 8,8 h de operación diaria (4,4 h de carga y 4,4 h de descarga). Como cada ciclo simulado dura 1 h (30 min de carga y 30 min de descarga) y el agua transportada es proporcional al tiempo de operación, esto equivale a unos 9 ciclos simulados por día. Supone flujo constante durante las 4,4 h. Cuando se hizo el "extra A" se comprobo que  el agua transportada es proporcional al tiempo de operación, se muestra en la parte de resultados.
- Precio del agua: 2222,52 CLP/m³. Cargo variable de agua potable (período no punta) de Aguas de Antofagasta para Antofagasta, Grupo Tarifario 1 (Aguas de Antofagasta, 2026).

-Volumen inicial de electrolito: 0,5 L por celda de 25 cm²
- Umbral θ de 1 % y 5 %: Variación de volumen del catolito que se tolera antes de actuar 
 

# Descripción modelo matemático


Las ecuaciones (1) a (8) corresponden al modelo publicado por Barros et al. (2026a) y están implementadas, sin modificar, en el código rfbmodel1D (Barros et al., 2026b). Los coeficientes numéricos son los del código. 
## 1. Dentro de la membrana: cuánta agua hay y cómo se mueve

**Qué calcula:** el contenido de agua $\lambda$ en cada punto de la membrana. **Para qué sirve:** es la variable central, porque de ella salen los flujos $N_{dif}$ y $N_{eod}$ del esquema. **De dónde sale:** Barros et al. (2026a), ecs. 31 y 32.

$$c_f\,\frac{\partial \lambda}{\partial t} + \frac{\partial N_w}{\partial x} = 0 \tag{1}$$

$$N_w = N_{dif} + N_{eod}, \qquad N_{dif} = -c_f\,D(\lambda,T)\,\frac{\partial \lambda}{\partial x}, \qquad N_{eod} = \zeta(\lambda,T)\,\frac{i_{io}}{F} \tag{2}$$

Aquí $c_f$ es la concentración de grupos sulfónicos de la membrana, $i_{io}$ es la corriente iónica (positiva al cargar y negativa al descargar) y $F$ es la constante de Faraday. 

**Los dos coeficientes.** $D$ se ajustó a datos experimentales de Nafion y se corrige con la temperatura (Barros et al., 2026a, ecs. 45 a 48). $\zeta$ es la correlación de Weber y Newman (2004, citado en Barros et al., 2026a), tal como está en el código.

$$D(\lambda,T)=D_{ref}(\lambda)\,\exp\!\left[2416\left(\frac{1}{300}-\frac{1}{T}\right)\right], \qquad \zeta(\lambda,T)=2{,}5\,\frac{\lambda}{22}\,\exp\!\left[\frac{4000}{R}\left(\frac{1}{303{,}15}-\frac{1}{T}\right)\right] \tag{3}$$



## 2. Borde del catolito: $N_{cat}$

**Qué calcula:** el agua que entra o sale de la membrana por el lado del catolito. **Para qué sirve:** es la flecha $N_{cat}$ del esquema, y su suma en el tiempo es el agua que gana el catolito (ecuación 9). **De dónde sale:** Barros et al. (2026a), ecs. 33 y 34.

$$N_{cat}=k'_{lw,ca}\,c_f\left(\lambda_{eq,cat}-\lambda_0\right), \qquad k'_{lw,ca}=\begin{cases}k_{lw,ca}\,f_{v,ca} & \text{sorción}\\ S_{desorp}\,k_{lw,ca}\,f_{v,ca} & \text{desorción}\end{cases} \tag{4}$$

Si $\lambda_0$ está bajo el equilibrio, la membrana absorbe agua; si está sobre él, la suelta, 10 veces más rápido ($S_{desorp}=10$, valor del código). 

**El equilibrio $\lambda_{eq,cat}$** depende del estado de carga y de la temperatura. Parte de un polinomio ajustado a datos de Tang et al. (2013, citado en Barros et al., 2026a) (ec. 35) y se le resta el agua que queda pegada al vanadio que entra a la membrana (Elgammal et al., 2017, citado en Barros et al., 2026a) (ec. 36).

$$\lambda_{eq,cat}=\lambda^{0}_{eq,cat}\!\left(a_{w,cat}\right)-N^{hy}_{V4}\,\frac{n_{V4}}{n_{SO_3H}}-N^{hy}_{V5}\,\frac{n_{V5}}{n_{SO_3H}} \tag{5}$$

Aquí $a_{w,cat}$ es la actividad de agua del catolito, que depende de $SOC$ y $T$ (datos de Ye et al., 2025); $N^{hy}_{V4}=5$ y $N^{hy}_{V5}=3$ son las moléculas de agua que retiene cada ion. 

## 3. Borde del hidrógeno: $N_{an}$

**Qué calcula:** el agua que la membrana intercambia con el lado del hidrógeno, con vapor y con líquido a la vez. **Para qué sirve:** es la flecha $N_{an}$ del esquema. **De dónde sale:** Barros et al. (2026a), ecs. 41 a 44.

$$N_{an}=\left(k'_{vw}+k'_{lw}\right)c_f\left(\lambda_{N}-\lambda_{eq,an}\right) \tag{6}$$

Aquí $\lambda_{N}$ es el contenido de agua de la membrana en su último nodo, del lado del hidrógeno. Soltar agua es más rápido que absorberla. El equilibrio $\lambda_{eq,an}$ viene de la isoterma de Nafion de Jalani y Datta (2005, citado en Barros et al., 2026a), y depende de una actividad de agua que suma la humdad relativa y la saturación de liquido (ecs. 39 y 40).

$$a_{w,an}=\frac{c_{vw}}{c_{sat}}+2\,s_r, \qquad \lambda_{eq,an}=\lambda_{eq}(a_{w,an}) \tag{7}$$

Aquí $c_{sat}$ es la concentración de vapor saturado y $s_r$ es la saturación reducida de líquido.

## 4. Lado del hidrógeno: ACL y AGDL

**Qué calcula:** cuánto vapor ($c_{vw}$) y cuánto líquido ($s$) hay en la capa catalítica (ACL) y en la capa de difusión (AGDL). **Para qué sirve:** fijan $\lambda_{eq,an}$ y con ello $N_{an}$. **De dónde sale:** Barros et al. (2026a)

$$l_{ACL}\,\varepsilon_{ACL}(1-s)\,\frac{dc_{vw}}{dt}=J_{iw,vw}-J_{vw}+R_w \tag{8a}$$

$$l_{ACL}\,\varepsilon_{ACL}\,\frac{\rho_{lw}}{M_w}\,\frac{ds}{dt}=J_{iw,lw}-J_{lw}-R_w \tag{8b}$$

llega agua de la membrana ($J_{iw}$, la parte de vapor y la de líquido de $N_{an}$), pasa vapor y líquido hacia la AGDL ($J_{vw}$ y $J_{lw}$), y el vapor se convierte en líquido, o al revés ($R_w$). El vapor se difunde, el líquido se mueve por la ley de Darcy (ec. 57).

Estas condiciones estan en los supuestos: humedad relativa de 100 %, sin líquido, 42 mol m⁻³ de hidrógeno y 103 000 Pa.

## 5. Resultado: cuánta agua gana el catolito

**Qué calcula:** el agua acumulada y el cambio de volumen del catolito. **Para qué sirve:** es lo que este proyecto quiere predecir. **De dónde sale:** de este trabajo. El tanque tiene volumen constante en la simulación, así que el volumen se calcula después, sumando en el tiempo el agua que sale de la membrana por el lado del cátodo.

$$n_w(t)=-A_{cell}\left[\int_0^t N_{1}\,dt' + c_f\,\Delta x_0\,\big(\lambda_0(t)-\lambda_0(0)\big)\right], \qquad \Delta V(t)=V_w\,n_w(t) \tag{9}$$






# Métodos numéricos

**Código base.** Uso rfbmodel1D (Barros et al., 2026b) tal como lo recibí, sin cambiar sus ecuaciones. Al código recibido se le aplicó solo la corrección de `submesh.py`, que se explica en el READ.ME

**Cómo se resuelve cada ecuación.**
- El modelo es un sistema de ecuaciones diferenciales-algebraicas (DAE) implícito, F(t, y, y′) = 0. Una parte son ecuaciones diferenciales (por ejemplo, λ en la membrana) y otra son restricciones algebraicas (por ejemplo, el potencial iónico de la membrana).
- En el espacio, el cátodo y la membrana se discretizan con volúmenes finitos 1-D, y el ánodo (ACL y AGDL) se trata como volúmenes concentrados 0-D. La malla es uniforme en la membrana y no uniforme en el cátodo. Uso NC = 100 y NM = 60
- En el tiempo, el DAE se integra con `solve_dae` (versión 0.2.4), método BDF, con un vector de tolerancia absoluta y una relativa de rtol = 1e-6 (el artículo usa 1e-7). El Jacobiano se calcula por diferencias finitas, de forma densa, porque el código no entrega un patrón de dispersión.
- Un DAE necesita un estado inicial consistente. El código lo obtiene con `fsolve` en dos pasos: primero las variables algebraicas y luego las derivadas. Se repite al cambiar entre carga y descarga, con la nueva corriente como condición de borde, sin reiniciar la celda.


**Problemas de estabilidad y precisión.**
- No hubo fallas de convergencia: en ninguna de las corridas del proyecto apareció la advertencia de que `solve_dae` no terminó con éxito.
- El error de balance de agua es alto en un tramo (20,67 % en la primera carga a 1000 A/m²), pero no es un problema de convergencia. La métrica |ΔW − ∫N dt| / |ΔW| se infla cuando ΔW es casi cero, aunque el error absoluto sea pequeño.
- Integrar los flujos sobre la salida interpolada del solver, en vez de sobre sus pasos propios, genera cerca de 8 % de error, contra cerca de 0,01 % con el solver.


# Bibliografía

Aguas de Antofagasta S.A. *Transparencia: valores de cargo fijo y cargos variables* [tabla de tarifas]. https://wwwprod.aguasantofagasta.cl/nosotros/transparencia/ 

Barros, J., Huerta, F., & Pino-Muñoz, C. A. (2026a). *Dynamic water transport and the impact of membrane structural changes in H2-X flow batteries* [Manuscrito enviado a publicación]. Elsevier.


Barros, J., Huerta, F. A. L., & Pino-Muñoz, C. A. (2026b). *Rfbmodel-1D* (v1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.22274872
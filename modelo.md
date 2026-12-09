
# Esquema físico

![Esquema físico del transporte de agua en la celda HVRFB](resultados/esquema_fisico.png)


**Tanque y catolito**

- `V_T`: volumen del electrolito en el tanque (m³), constante en la simulación
- `c_V4`, `c_V5`, `c_H`, `c_HSO4`: concentraciones de V⁴⁺, V⁵⁺, H⁺ y HSO₄⁻ en el tanque (mol/m³)
- `u_ip`: velocidad del electrolito, (viene en la guia) (m/s)
- `SOC`: estado de carga
- `a_w`: actividad de agua del catolito
- `λ_eq,cat`: contenido de agua de la membrana en equilibrio con el catolito

**Membrana**

- `x`: coordenada, positiva hacia el ánodo (m)
- `L_m`: espesor de la membrana (127 µm)
- `λ`: moléculas de agua por grupo sulfónico de la membrana
- `i_io`: densidad de corriente iónica en la membrana (A/m²)
- `N_cat`: flujo de agua entre el catolito y la membrna (mol/(m²·s))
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


# Descripción modelo físico
-trasnportes de agua: difusion y arrastre (explicar que son con citas)


- supuestos:
1. tanque vol cte
2. temp cte
3. caudal cte
4. ciclos 30 min

supuestos de datos:
1. cantidad de cilos por dia(FUENTE)
2. precio agua (FUENTE)
3. volumen cte 


# Descripción modelo matemático


# Métodos numéricos

# Limitaciones modelo
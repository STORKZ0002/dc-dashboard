import streamlit as st
import pandas as pd
import numpy as np

st.title("Gestión Energética")
st.caption("Seguimiento de eficiencia energética con enfoque en indicador PUE.")

# Calculadora de PUE
st.subheader("Calculadora de PUE en Tiempo Real")
col1, col2 = st.columns(2)

with col1:
    it_load = st.number_input("Carga de Equipos IT (kW)", min_value=1.0, value=100.0)
with col2:
    total_facility_power = st.number_input("Energía Total de la Instalación (kW)", min_value=1.0, value=150.0)

pue = total_facility_power / it_load
st.metric("PUE Calculado", f"{pue:.2f}")

if pue <= 1.5:
    st.success("Resultado: eficiencia alta")
elif pue <= 2.0:
    st.warning("Resultado: eficiencia media")
else:
    st.error("Resultado: eficiencia baja, se recomienda optimización")

# Gráfico de tendencia (serie de ejemplo)
st.divider()
st.subheader("Tendencia de Consumo Histórico")
chart_data = pd.DataFrame(
    np.random.randn(20, 2),
    columns=['Carga IT', 'Sistemas de Enfriamiento']
)
st.area_chart(chart_data)
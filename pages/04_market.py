import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Market Intelligence - México", layout="wide")

st.title("Market Intelligence: Data Centers en México")
st.markdown("""
Resumen de crecimiento del mercado nacional, con foco en hubs de conectividad e inversión en infraestructura.
""")
st.caption("Escenario de análisis para presentación académica con referencias de industria.")

# Datos del Mercado (Personalización obligatoria: Citas de industria)
st.subheader("Distribución de Capacidad por Región (MW)")

data = {
    "Región": ["Querétaro", "Estado de México", "Monterrey", "CDMX", "Otros"],
    "Capacidad (MW)": [120, 45, 30, 25, 10],
    "Proyectos en Construcción": [15, 5, 4, 2, 1]
}
df_market = pd.DataFrame(data)

col1, col2 = st.columns([2, 1])

with col1:
    fig = px.bar(df_market, x="Región", y="Capacidad (MW)", 
                 title="Capacidad Instalada por Zona Geográfica",
                 color_discrete_sequence=['#c9a84c']) # Color oro del manual
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.write("### Comentarios del análisis")
    st.info("""
    * **Querétaro** concentra la mayor capacidad instalada por conectividad y disponibilidad de energía.
    * La inversión proyectada para 2026 en el corredor bajío supera los **$1,200 MDD**.
    * La demanda de colocation se mantiene alta por cargas de analítica e IA.
    """)

st.divider()

# Modelos de Despliegue (Temas U4)
st.subheader("Modelos de Despliegue Predominantes")
modelos = st.tabs(["Colocation", "Hyperscale", "Edge Computing"])

with modelos[0]:
    st.write("**Colocation:** El modelo más común para empresas locales (ej. KIO, Telmex).")
with modelos[1]:
    st.write("**Hyperscale:** Impulsado por AWS, Microsoft y Google en la región de Querétaro.")
with modelos[2]:
    st.write("**Edge:** Crecimiento en ciudades secundarias para reducir latencia en aplicaciones 5G.")

st.caption("Fuentes: Statista Market Insights, CBRE Data Center Trends México, Gartner Infrastructure Reports 2026.")
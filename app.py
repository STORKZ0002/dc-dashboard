import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="DC-Ops Dashboard | Diego Juarez",
    page_icon="DC",
    layout="wide"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #071120 0%, #0b1c33 100%);
    }
    h1, h2, h3 {
        color: #f2f5f7 !important;
    }
    [data-testid="stMetricValue"] {
        color: #3dd6c6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Título principal con estilo personalizado
st.markdown("# DC-Ops Dashboard")
st.subheader("Data Center Administration & Market Intelligence")

st.info("Tablero académico para monitorear operación, energía, seguridad y mercado de un data center en México.")

# Sección de resumen operativo
col1, col2, col3 = st.columns(3)
col1.metric("Uptime SLA (30d)", "99.982%", "0.004%")
col2.metric("PUE Actual", "1.41", "-0.03")
col3.metric("Incidentes Abiertos", "1", "-2")

st.divider()
st.write("Proyecto desarrollado por Diego Juarez | Ingeniería de Datos | Universidad Politécnica de Yucatán")
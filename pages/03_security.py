import streamlit as st
import plotly.express as px
import pandas as pd

st.title("Seguridad y Cumplimiento")
st.caption("Panel de referencia para eventos de ciberseguridad y control físico.")

tab1, tab2 = st.tabs(["Seguridad Lógica (Ciber)", "Seguridad Física"])

with tab1:
    st.subheader("Intentos de acceso no autorizados")
    # Gráfico de incidentes
    incidents = pd.DataFrame({
        "Tipo": ["Brute Force", "DDoS", "Malware", "Phishing"],
        "Cantidad": [45, 12, 5, 20]
    })
    fig = px.pie(incidents, values='Cantidad', names='Tipo', hole=0.4, title="Incidentes de red (últimas 24 horas)")
    st.plotly_chart(fig)

with tab2:
    st.subheader("Control de acceso biométrico")
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.write("**Registros recientes en sala de máquinas:**")
        st.code("""
        10:45 AM - Diego Juarez - Acceso Concedido
        11:20 AM - Invitado Ext - Acceso Denegado
        01:15 PM - Mantenimiento - Acceso Concedido
        """)
    
    with col_b:
        st.warning("Alerta: sensor de puerta Rack 4 desalineado.")
        st.info("Estado de cámaras CCTV: 100% operativas")

st.divider()
st.subheader("Certificaciones Vigentes")
st.checkbox("ISO 27001", value=True, disabled=True)
st.checkbox("TIA-942 (Tier IV)", value=True, disabled=True)
st.checkbox("PCI-DSS", value=False)
import streamlit as st

st.set_page_config(page_title="Emerging Tech", layout="wide")

st.title("Tecnologías Emergentes en Data Centers")
st.caption("Resumen técnico de tendencias con adopción en progreso durante 2026.")

st.markdown("""
Panorama de innovaciones que están impactando la operación de centros de datos.
""")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Liquid Cooling (Enfriamiento Líquido)")
    st.write("""
    Con la mayor densidad de GPUs para IA, el enfriamiento por aire empieza a ser insuficiente.
    * **Direct-to-Chip:** El refrigerante pasa directo por el procesador.
    * **Immersion Cooling:** Los servidores se sumergen en fluido dieléctrico.
    """)
    st.progress(85, text="Adopción en Hyperscalers")

with col2:
    st.subheader("IA para DCIM")
    st.write("""
    El uso de modelos de ML ayuda a predecir fallas y ajustar consumo de energía en tiempo real.
    * Mantenimiento predictivo.
    * Gestión de carga según demanda.
    """)
    st.progress(60, text="Implementación en Centros Tier IV")

st.divider()

# Radar Tecnológico
st.subheader("Radar de Adopción 2026")
tech_data = {
    "Tecnología": ["Hydrogen Fuel Cells", "Micro-Modular DCs", "Quantum-Ready Infrastructure", "Robotic Hands-Free Ops"],
    "Estado": ["Piloto", "Despliegue", "Investigación", "Piloto"]
}
st.table(tech_data)
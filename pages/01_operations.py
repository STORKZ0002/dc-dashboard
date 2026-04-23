import streamlit as st
import pandas as pd

st.title("Operaciones de Servidores")
st.caption("Datos de referencia para una sala empresarial en Querétaro (escenario de laboratorio).")

# Métricas rápidas
col1, col2, col3 = st.columns(3)
col1.metric("Servidores Activos", "128", "6")
col2.metric("Uso de CPU Promedio", "62%", "-3%")
col3.metric("Tickets Pendientes", "3", "-2")

st.divider()

# Tabla de Inventario de Servidores
st.subheader("Estado del Rack - Sala A")
st.write("La tabla muestra estado operativo, carga y temperatura por servidor.")

df_servers = pd.DataFrame([
    {"ID": "QROA-101", "Hostname": "SRV-ERP-101", "Estado": "Online", "Carga CPU": "54%", "Temperatura": "21°C"},
    {"ID": "QROA-102", "Hostname": "SRV-SQL-PRD", "Estado": "Online", "Carga CPU": "73%", "Temperatura": "22°C"},
    {"ID": "QROA-103", "Hostname": "SRV-ETL-01", "Estado": "Mantenimiento", "Carga CPU": "18%", "Temperatura": "20°C"},
    {"ID": "QROA-104", "Hostname": "SRV-API-GW", "Estado": "Online", "Carga CPU": "61%", "Temperatura": "22°C"},
    {"ID": "QROA-105", "Hostname": "SRV-BACKUP", "Estado": "Offline", "Carga CPU": "0%", "Temperatura": "19°C"},
    {"ID": "QROA-106", "Hostname": "SRV-MON-01", "Estado": "Online", "Carga CPU": "47%", "Temperatura": "21°C"},
    {"ID": "QROA-107", "Hostname": "SRV-WEB-01", "Estado": "Online", "Carga CPU": "66%", "Temperatura": "23°C"},
    {"ID": "QROA-108", "Hostname": "SRV-WEB-02", "Estado": "Online", "Carga CPU": "58%", "Temperatura": "22°C"},
])

status_filter = st.multiselect(
    "Filtrar por estado",
    options=["Online", "Mantenimiento", "Offline"],
    default=["Online", "Mantenimiento", "Offline"],
)
filtered_df = df_servers[df_servers["Estado"].isin(status_filter)]

# Aplicar color según estado
def color_status(val):
    color = 'green' if val == 'Online' else 'red' if val == 'Offline' else 'orange'
    return f'color: {color}'

styler = filtered_df.style
if hasattr(styler, "map"):
    styler = styler.map(color_status, subset=["Estado"])
else:
    styler = styler.applymap(color_status, subset=["Estado"])

st.dataframe(styler, use_container_width=True)
st.download_button(
    "Exportar inventario filtrado (CSV)",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="inventario_sala_a.csv",
    mime="text/csv",
)
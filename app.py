import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Monitoreo Río Guaire", layout="wide")

st.title("🌊 Monitoreo de Calidad del Agua - Río Guaire")
st.markdown("**Estaciones:** Las Mercedes | Antímano | El Valle")

# Leer el archivo local directamente
df = pd.read_csv('rio_guaire_sensores.csv')
st.success("✅ Datos cargados correctamente")

# Mostrar vista previa
st.subheader("📋 Vista previa de los datos")
st.dataframe(df.head(10))

# Gráfico principal
st.subheader("📉 Oxígeno disuelto (mg/L)")
fig = px.line(
    df, 
    x='hora', 
    y='oxigeno', 
    color='estacion',
    markers=True,
    title="Evolución del oxígeno disuelto por estación"
)
fig.add_hline(y=5, line_dash="dash", line_color="red",
              annotation_text="Decreto 883 (5 mg/L)")
st.plotly_chart(fig, use_container_width=True)

# Alertas
alertas = df[df['oxigeno'] < 3]
if not alertas.empty:
    st.warning(f"⚠️ Alerta: {len(alertas)} registros con oxígeno bajo")
    st.dataframe(alertas)
else:
    st.success("✅ Sin alertas críticas")

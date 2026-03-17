import streamlit as st
from pathlib import Path

def read_markdown_file(markdown_file):
  try:
    return Path(markdown_file).read_text()
  except FileNotFoundError:
    return f"Error: {markdown_file} not found."

st.title("Proyecto Centro Cultural")
st.text("Antes de leer, recomiendo ver:")
col1, col2 = st.columns(2)
with col1:
  st.link_button("Referencia 1", "https://www.instagram.com/reels/C2m6ROqLbW1/")

with col2:
  st.link_button("Referencia 2", "https://www.youtube.com/watch?v=4OBmC5JL7Z4")
st.markdown("---")

introduccion_file_path = "docs/1_introduccion.md"
st.markdown(read_markdown_file(introduccion_file_path), unsafe_allow_html=True)
st.markdown("---")

contexto_y_oportunidad_file_path = "docs/2_contexto_y_oportunidad.md"
st.markdown(read_markdown_file(contexto_y_oportunidad_file_path), unsafe_allow_html=True)
st.markdown("---")

objetivos_del_centro_cultural_file_path = "docs/3_objetivos_del_centro_cultural.md"
st.markdown(read_markdown_file(objetivos_del_centro_cultural_file_path), unsafe_allow_html=True)
st.markdown("---")

espacio_y_ubicacion_file_path = "docs/4_espacio_y_ubicacion.md"
st.markdown(read_markdown_file(espacio_y_ubicacion_file_path), unsafe_allow_html=True)
st.markdown("---")

actividades_propuestas_file_path = "docs/5_actividades_propuestas.md"
st.markdown(read_markdown_file(actividades_propuestas_file_path), unsafe_allow_html=True)
st.markdown("---")

modelo_de_funcionamiento_file_path = "docs/6_modelo_de_funcionamiento.md"
st.markdown(read_markdown_file(actividades_propuestas_file_path), unsafe_allow_html=True)
st.markdown("---")

sustento_economico_file_path = "docs/7_sustento_economico.md"
st.markdown(read_markdown_file(sustento_economico_file_path), unsafe_allow_html=True)
st.markdown("---")

impacto_cultural_y_social_file_path = "docs/8_impacto_cultural_y_social.md"
st.markdown(read_markdown_file(impacto_cultural_y_social_file_path), unsafe_allow_html=True)
st.markdown("---")

plan_de_crecimiento_file_path = "docs/9_plan_de_crecimiento.md"
st.markdown(read_markdown_file(plan_de_crecimiento_file_path), unsafe_allow_html=True)
st.markdown("---")

conclusion_file_path = "docs/10_conclusion.md"
st.markdown(read_markdown_file(conclusion_file_path), unsafe_allow_html=True)
st.markdown("---")
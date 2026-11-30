import streamlit as st


DESTINOS = {
    "Maquinaria": [
        "Tractores",
        "Guadañas",
        "Riego y Drenaje",
        "Equipos de Ordeño",
        "Agricultura de Precisión"
    ],

    "Siembra": [
        "Papa",
        "Maíz",
        "Yuca",
        "Arroz",
        "Café",
        "Cacao"
    ],

    "Comercialización": [
        "Centro de Acopio",
        "Empaque",
        "Transporte",
        "Transformación Primaria"
    ],

    "Servicios de Apoyo": [
        "Asistencia Técnica",
        "Certificaciones",
        "Agricultura Digital",
        "Estudios de Suelo"
    ]
}


def render_destino(df):

    st.subheader("💰 ¿Qué desea financiar?")

    categoria = st.selectbox(
        "Categoría de financiación",
        list(DESTINOS.keys())
    )

    destino = st.selectbox(
        "Destino específico",
        DESTINOS[categoria]
    )

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "perfil"
            st.rerun()

    with c2:

        if st.button(
            "Ver programas ➡",
            type="primary"
        ):

            st.session_state.categoria = categoria
            st.session_state.destino = destino
            st.session_state.pantalla = "programas"

            st.rerun()

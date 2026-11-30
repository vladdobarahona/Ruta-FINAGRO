import streamlit as st

from finagro_clasificador import clasificar


def render_paso1(session, uvb):

    st.subheader("Clasificación")

    ingresos = st.number_input(
        "Ingresos",
        min_value=0.0
    )

    activos = st.number_input(
        "Activos",
        min_value=0.0
    )

    monto = st.number_input(
        "Monto",
        min_value=0.0
    )

    if st.button("Clasificar"):

        session.opciones = clasificar(
            ingresos,
            activos,
            monto,
            uvb,
        )

        if session.opciones:
            session.grupo = session.opciones[0]

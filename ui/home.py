import streamlit as st

from config import NOMBRE_APP


def seleccionar_productor(tipo):

    st.session_state.tipo_productor = tipo
    st.session_state.pantalla = "perfil"
    st.rerun()


def render_home():

    st.markdown(
        f"""
        <h1 class='main-title'>{NOMBRE_APP}</h1>
        <p class='sub-title'>
        Descubre las alternativas de financiación FINAGRO
        a través de una experiencia guiada.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("## Seleccione su tipo de productor")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.markdown(
            """
            <div class='card-verde'>
            <h3>🌱 Pequeño Productor</h3>
            <p>
            Acceso a líneas diferenciadas,
            subsidios y apoyos especiales.
            </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "Ingresar",
            key="pp",
            on_click=seleccionar_productor,
            args=("Pequeño Productor",)
        )

    with c2:

        st.markdown(
            """
            <div class='card-verde'>
            <h3>🚜 Mediano Productor</h3>
            <p>
            Soluciones para crecimiento,
            modernización y expansión.
            </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "Ingresar",
            key="mp",
            on_click=seleccionar_productor,
            args=("Mediano Productor",)
        )

    with c3:

        st.markdown(
            """
            <div class='card-verde'>
            <h3>🏭 Gran Productor</h3>
            <p>
            Alternativas para proyectos
            empresariales y agroindustriales.
            </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "Ingresar",
            key="gp",
            on_click=seleccionar_productor,
            args=("Gran Productor",)
        )

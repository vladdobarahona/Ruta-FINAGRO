import streamlit as st


def render_perfil():

    tipo = st.session_state.tipo_productor

    st.subheader("👤 Perfil del productor")

    st.caption(f"Tipo seleccionado: {tipo}")

    perfiles = []

    if tipo == "Pequeño Productor":

        perfiles = [
            "Mujer Rural PP",
            "Joven Rural PP",
            "Campesino PP",
            "Pequeño Productor General"
        ]

    elif tipo == "Mediano Productor":

        perfiles = [
            "Mujer Rural MP",
            "Joven Rural MP",
            "Campesino MP",
            "Mediano Productor General"
        ]

    elif tipo == "Gran Productor":

        perfiles = [
            "Mujer Rural GP",
            "Joven Rural GP",
            "Campesino GP",
            "Gran Productor General"
        ]

    seleccion = st.radio(
        "Seleccione su perfil",
        perfiles
    )

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "home"
            st.rerun()

    with c2:

        if st.button("Continuar ➡", type="primary"):

            st.session_state.perfil = seleccion
            st.session_state.pantalla = "destino"
            st.rerun()

import streamlit as st

def render_perfil(df_productor):

    clasificacion = st.session_state.tipo_productor

    st.subheader("👤 Perfil del productor")

    st.caption(
        f"Clasificación seleccionada: {clasificacion}"
    )

    perfiles = sorted(
        {
            fila.get("DES_SUB_TIPO_PRODUCTOR", "")
            for fila in df_productor
            if fila.get("DES_CLASIFICACION_PRODUCTOR") == clasificacion
            and fila.get("DES_SUB_TIPO_PRODUCTOR")
        }
    )

    if len(perfiles) == 0:

        st.warning(
            """
            No se encontraron perfiles
            para la clasificación seleccionada.
            """
        )

        if st.button("⬅ Volver"):
            st.session_state.pantalla = "home"
            st.rerun()

        return

    st.metric(
        "Perfiles disponibles",
        len(perfiles)
    )

    seleccion = st.selectbox(
        "Seleccione el perfil del productor",
        perfiles
    )

    st.info(
        f"""
        Clasificación: {clasificacion}

        Perfil seleccionado: {seleccion}
        """
    )

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "home"
            st.rerun()

    with c2:

        if st.button(
            "Continuar ➡",
            type="primary"
        ):

            st.session_state.perfil = seleccion
            st.session_state.pantalla = "destino"
            st.rerun()

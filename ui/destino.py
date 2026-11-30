import streamlit as st


def render_destino(df):

    st.subheader("💰 ¿Qué desea financiar?")

    # --------------------------------------------------
    # ACTIVIDAD FINANCIABLE
    # --------------------------------------------------

    actividades = sorted(
        df["Actividad financiable"]
        .dropna()
        .astype(str)
        .unique()
    )

    actividad = st.selectbox(
        "Actividad financiable",
        actividades
    )

    tmp = df[
        df["Actividad financiable"] == actividad
    ].copy()

    # --------------------------------------------------
    # LÍNEA DE CRÉDITO
    # --------------------------------------------------

    lineas = sorted(
        tmp["Línea de crédito"]
        .dropna()
        .astype(str)
        .unique()
    )

    linea = st.selectbox(
        "Línea de crédito",
        lineas
    )

    tmp = tmp[
        tmp["Línea de crédito"] == linea
    ].copy()

    # --------------------------------------------------
    # GRUPO
    # --------------------------------------------------

    grupos = sorted(
        tmp["Grupo"]
        .dropna()
        .astype(str)
        .unique()
    )

    grupo = st.selectbox(
        "Grupo",
        grupos
    )

    tmp = tmp[
        tmp["Grupo"] == grupo
    ].copy()

    # --------------------------------------------------
    # DESTINO
    # --------------------------------------------------

    destinos = sorted(
        tmp["Destino"]
        .dropna()
        .astype(str)
        .unique()
    )

    destino = st.selectbox(
        "Destino específico",
        destinos
    )

    # --------------------------------------------------
    # RESUMEN
    # --------------------------------------------------

    st.info(
        f"""
        Actividad financiable: {actividad}

        Línea de crédito: {linea}

        Grupo: {grupo}

        Destino: {destino}
        """
    )

    # --------------------------------------------------
    # BOTONES
    # --------------------------------------------------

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

            st.session_state.actividad = actividad

            st.session_state.linea_credito = linea

            st.session_state.grupo = grupo

            st.session_state.destino = destino

            st.session_state.pantalla = "programas"

            st.rerun()

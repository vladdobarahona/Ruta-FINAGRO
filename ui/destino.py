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
        f"Actividad financiable ({len(actividades)})",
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
        f"Línea de crédito ({len(lineas)})",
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
        f"Grupo ({len(grupos)})",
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
        f"Destino específico ({len(destinos)})",
        destinos
    )

    # --------------------------------------------------
    # RESUMEN
    # --------------------------------------------------

    st.info(
        f"""
    **Clasificación:** {st.session_state.tipo_productor}
    
    **Perfil:** {st.session_state.perfil}
    
    **Actividad financiable:** {actividad}
    
    **Línea de crédito:** {linea}
    
    **Grupo:** {grupo}
    
    **Destino:** {destino}
    """
    )

    # --------------------------------------------------
    # BOTONES
    # --------------------------------------------------

    c1, c2 = st.columns(2)

    with c1:

        if st.button(
            "⬅ Volver",
            use_container_width=True
        ):
            st.session_state.pantalla = "perfil"
            st.rerun()

    with c2:

        if st.button(
            "Ver programas ➡",
            type="primary",
            use_container_width=True
        ):
            st.session_state.actividad = actividad
            st.session_state.linea_credito = linea
            st.session_state.grupo = grupo
            st.session_state.destino = destino

            st.session_state.pantalla = "programas"
            st.rerun()

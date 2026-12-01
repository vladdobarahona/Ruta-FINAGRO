import streamlit as st

def render_programas(
    df_prog_dest,
    df_prog_prod,
    df_prog_tasa
):

    st.subheader("📋 Programas compatibles")

    destino = st.session_state.destino
    tipo_productor = st.session_state.tipo_productor
    st.write("tipo_productor session:", tipo_productor)
    
    if len(df_prog_prod) > 0:
        st.write(
            "Valores TIPO_PRODUCTOR encontrados:",
            sorted(
                {
                    str(x.get("TIPO_PRODUCTOR", ""))
                    for x in df_prog_prod
                }
            )
        )
    # ==================================================
    # PROGRAMAS POR DESTINO
    # ==================================================

    cod_destino = str(destino)[:6]

    programas_destino = {
        str(fila.get("nombrePrograma", "")).strip()
        for fila in df_prog_dest
        if str(fila.get("cod_destino", "")).strip() == cod_destino
    }

    # ==================================================
    # PROGRAMAS POR PRODUCTOR
    # ==================================================

    programas_productor = {
        str(fila.get("nombrePrograma", "")).strip()
        for fila in df_prog_prod
        if str(fila.get("TIPO_PRODUCTOR", "")).strip()
        == str(tipo_productor).strip()
    }

    # ==================================================
    # INTERSECCIÓN
    # ==================================================

    programas_validos = (
        programas_destino.intersection(
            programas_productor
        )
    )

    if len(programas_validos) == 0:

        st.warning(
            """
            No se encontraron programas compatibles
            para la combinación seleccionada.
            """
        )

        if st.button("⬅ Volver"):
            st.session_state.pantalla = "destino"
            st.rerun()

        return

    # ==================================================
    # TASAS
    # ==================================================

    programas_resultado = [
        fila
        for fila in df_prog_tasa
        if str(
            fila.get("nombrePrograma", "")
        ).strip() in programas_validos
    ]

    st.success(
        f"Se encontraron {len(programas_resultado)} programas."
    )

    # ==================================================
    # VISUALIZACIÓN
    # ==================================================

    for r in programas_resultado:

        with st.container(border=True):

            st.subheader(
                r.get("nombrePrograma", "")
            )

            c1, c2, c3, c4 = st.columns(4)

            with c1:
                st.metric(
                    "Subsidio",
                    r.get("SUBSIDIO", "")
                )

            with c2:
                st.metric(
                    "Puntos",
                    r.get("PUNTOS_SUBSIDIO", "")
                )

            with c3:
                st.metric(
                    "Tasa",
                    r.get("TASA_REDESCUENTO", "")
                )

            with c4:
                st.metric(
                    "FAG",
                    r.get("FAG", "")
                )

    # ==================================================
    # GUARDAR RESULTADO
    # ==================================================

    st.session_state.programas = programas_resultado

    # ==================================================
    # BOTONES
    # ==================================================

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "destino"
            st.rerun()

    with c2:

        if st.button(
            "Generar resumen ➡",
            type="primary"
        ):

            st.session_state.pantalla = "resumen"
            st.rerun()

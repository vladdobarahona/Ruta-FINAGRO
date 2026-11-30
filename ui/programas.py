import streamlit as st
import pandas as pd


def render_programas(
    df_prog_dest,
    df_prog_prod,
    df_prog_tasa
):

    st.subheader("📋 Programas compatibles")

    destino = st.session_state.destino

    tipo_productor = st.session_state.tipo_productor

    # ==================================================
    # PROGRAMAS POR DESTINO
    # ==================================================

    cod_destino = str(destino)[:6]

    programas_destino = set(
        df_prog_dest.loc[
            df_prog_dest["cod_destino"].astype(str)
            == cod_destino,
            "nombrePrograma"
        ].astype(str)
    )

    # ==================================================
    # PROGRAMAS POR PRODUCTOR
    # ==================================================

    programas_productor = set(
        df_prog_prod.loc[
            df_prog_prod["TIPO_PRODUCTOR"].astype(str)
            == str(tipo_productor),
            "nombrePrograma"
        ].astype(str)
    )

    # ==================================================
    # INTERSECCIÓN
    # ==================================================

    programas_validos = programas_destino.intersection(
        programas_productor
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

    tmp = df_prog_tasa[
        df_prog_tasa["nombrePrograma"]
        .astype(str)
        .isin(programas_validos)
    ].copy()

    st.success(
        f"Se encontraron {len(tmp)} programas."
    )

    # ==================================================
    # VISUALIZACIÓN
    # ==================================================

    for _, r in tmp.iterrows():

        with st.container(border=True):

            st.subheader(
                r["nombrePrograma"]
            )

            c1, c2, c3, c4 = st.columns(4)

            with c1:

                st.metric(
                    "Subsidio",
                    r["SUBSIDIO"]
                )

            with c2:

                st.metric(
                    "Puntos",
                    r["PUNTOS_SUBSIDIO"]
                )

            with c3:

                st.metric(
                    "Tasa",
                    r["TASA_REDESCUENTO"]
                )

            with c4:

                st.metric(
                    "FAG",
                    r["FAG"]
                )

    # ==================================================
    # GUARDAR RESULTADO
    # ==================================================

    st.session_state.programas = tmp.copy()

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

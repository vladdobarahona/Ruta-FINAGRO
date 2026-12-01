import streamlit as st
import pandas as pd


def render_programas(
    df_prog_dest,
    df_prog_prod,
    df_prog_tasa
):

    st.subheader("📋 Programas compatibles")

    destino = st.session_state.destino
    
    perfil = st.session_state.perfil
    
    st.write("perfil session:", perfil)
    st.write("Destino seleccionado:", destino)

    # ==================================================
    # PROGRAMAS POR DESTINO
    # ==================================================

    cod_destino = str(destino)[:6]

    programas_destino = set(
        df_prog_dest.loc[
            df_prog_dest["cod_destino"].astype(str) == cod_destino,
            "nombrePrograma"
        ]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
    )

    # ==================================================
    # PROGRAMAS POR PERFIL
    # ==================================================

    programas_productor = set(
        df_prog_prod.loc[
            df_prog_prod[
                "NOMBRE TIPO DE PRODUCTOR Ó AGRUPACIÓN"
            ].astype(str).str.strip()
            ==
            str(perfil).strip(),
            "nombrePrograma"
        ]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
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
    # TASAS / CONDICIONES
    # ==================================================

    programas_resultado = df_prog_tasa.loc[
        df_prog_tasa["nombrePrograma"]
        .astype(str)
        .str.strip()
        .isin(programas_validos)
    ].copy()

    st.success(
        f"Se encontraron {len(programas_resultado)} registros."
    )

    # ==================================================
    # VISUALIZACIÓN
    # ==================================================

    for _, r in programas_resultado.iterrows():

        with st.container(border=True):

            st.subheader(
                str(r.get("nombrePrograma", ""))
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

        if st.button(
            "⬅ Volver",
            use_container_width=True
        ):

            st.session_state.pantalla = "destino"
            st.rerun()

    with c2:

        if st.button(
            "Generar resumen ➡",
            type="primary",
            use_container_width=True
        ):

            st.session_state.pantalla = "resumen"
            st.rerun()

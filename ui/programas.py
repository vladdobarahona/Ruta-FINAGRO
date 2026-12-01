import pandas as pd
import streamlit as st


def construir_tasa(base, valor):

    if pd.isna(base):
        base = ""

    if pd.isna(valor):
        return str(base)

    try:

        valor = float(valor)

        if valor == 0:
            return str(base)

        signo = "+" if valor > 0 else "-"

        return f"{base} {signo} {abs(valor)}"

    except Exception:

        return f"{base} {valor}"


def render_programas(
    df_prog_dest,
    df_prog_prod,
    df_prog_tasa
):

    st.subheader("📋 Programas compatibles")

    destino = st.session_state.destino
    perfil = st.session_state.perfil

    # ==================================================
    # PROGRAMAS POR DESTINO
    # ==================================================

    cod_destino = str(destino)[:6]

    programas_destino = set(
        df_prog_dest.loc[
            df_prog_dest["cod_destino"].astype(str)
            == cod_destino,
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
            ]
            .astype(str)
            .str.strip()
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
    # CONDICIONES FINANCIERAS
    # ==================================================

    programas_resultado = (

    df_prog_tasa[
    
            (
                df_prog_tasa["nombrePrograma"]
                .astype(str)
                .str.strip()
                .isin(programas_validos)
            )
    
            &
    
            (
                df_prog_tasa[
                    "NOMBRE TIPO DE PRODUCTOR Ó AGRUPACIÓN"
                ]
                .astype(str)
                .str.strip()
    
                ==
    
                str(perfil).strip()
            )
    
        ]
    
        .copy()
    
    )
    # --------------------------------------------------
    # DEDUPLICACIÓN
    # --------------------------------------------------

    if "cod_criterio" in programas_resultado.columns:

        programas_resultado = (
            programas_resultado
            .drop(columns=["cod_criterio"])
            .drop_duplicates()
        )
    # --------------------------------------------------
    # VARIABLES CALCULADAS
    # --------------------------------------------------

    programas_resultado["Tiene Subsidio"] = (
        programas_resultado[
            "PERIODO DE RECONOCIMIENTO"
        ]
        .notna()
    )

    programas_resultado["Subsidio Territorial"] = (
        programas_resultado[
            "aplicaProgramaSubsidioTerritorial"
        ]
        .fillna("")
        .astype(str)
        .apply(
            lambda x: "Sí"
            if x.strip() == "0"
            else "No"
        )
    )

    programas_resultado["Tasa Interés Final"] = (
        programas_resultado.apply(
            lambda r: construir_tasa(
                r["TASA BASE DE INTERES"],
                r["TASA DE INTERÉS"]
            ),
            axis=1
        )
    )

    programas_resultado["Tasa Redescuento Final"] = (
        programas_resultado.apply(
            lambda r: construir_tasa(
                r["TASA BASE REDESCUENTO"],
                r["TASA DE REDESCUENTO"]
            ),
            axis=1
        )
    )

    # ==================================================
    # FILTRO SUBSIDIO
    # ==================================================

    filtro_subsidio = st.radio(
        "💵 Programas con subsidio",
        [
            "Todos",
            "Con subsidio",
            "Sin subsidio"
        ],
        horizontal=True
    )

    df_view = programas_resultado.copy()

    if filtro_subsidio == "Con subsidio":

        df_view = df_view[
            df_view["Tiene Subsidio"]
        ]

    elif filtro_subsidio == "Sin subsidio":

        df_view = df_view[
            ~df_view["Tiene Subsidio"]
        ]

    st.info(
        f"""
    Perfil seleccionado: {perfil}
    
    Programas asociados al perfil: {len(programas_productor)}
    
    Programas asociados al destino: {len(programas_destino)}
    
    Programas compatibles: {len(programas_validos)}
    """
    )
    # ==================================================
    # VISUALIZACIÓN
    # ==================================================

    for _, r in df_view.iterrows():

        with st.container(border=True):

            st.subheader(
                str(r["nombrePrograma"])
            )

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                        "Subsidio",
                        "Sí"
                        if r["Tiene Subsidio"]
                        else "No"
                    )

            with c2:

                st.metric(
                    "Subsidio territorial",
                    r["Subsidio Territorial"]
                )

            with c3:
                puntos_subsidio = r.get(
                    "PUNTOS DE SUBSIDIO"
                )
                
                if pd.isna(puntos_subsidio):
                    puntos_subsidio = "NO"
                
                st.metric(
                    "Puntos subsidio",
                    puntos_subsidio
                )
                
            st.markdown("### Condiciones")

            cc1, cc2, cc3 = st.columns(3)

            with cc1:

                st.write(
                    "**Tasa de interés**"
                )

                st.write(
                    r["Tasa Interés Final"]
                )

            with cc2:

                st.write(
                    "**Tasa redescuento**"
                )

                st.write(
                    r["Tasa Redescuento Final"]
                )

            with cc3:

                st.write(
                    "**Tipo de tasa**"
                )

                st.write(
                    str(
                        r.get(
                            "TIPO DE TASA",
                            ""
                        )
                    )
                )

            st.write(
                "**Plazo (meses):**",
                r.get(
                    "PLAZOS EN MESES",
                    ""
                )
            )

            if pd.notna(
                r.get(
                    "PERIODO DE RECONOCIMIENTO"
                )
            ):

                st.write(
                    "**Periodo de reconocimiento:**",
                    r[
                        "PERIODO DE RECONOCIMIENTO"
                    ]
                )

    # ==================================================
    # GUARDAR RESULTADO
    # ==================================================

    st.session_state.programas = (
        df_view.to_dict("records")
    )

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

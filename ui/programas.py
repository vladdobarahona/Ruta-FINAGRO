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

            df_prog_dest["cod_destino"]
            .astype(str)
            .str.replace(".0", "", regex=False)
            .str.strip()

            ==

            cod_destino,

            "nombrePrograma"

        ]

        .dropna()
        .astype(str)
        .str.strip()

    )

    # ==================================================
    # PROGRAMAS POR PRODUCTOR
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

    )

    # ==================================================
    # INTERSECCIÓN
    # ==================================================

    programas_validos = (
        programas_destino
        .intersection(programas_productor)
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

    # ==================================================
    # DEDUPLICACIÓN
    # ==================================================

    if "cod_criterio" in programas_resultado.columns:

        programas_resultado = (

            programas_resultado

            .drop(
                columns=["cod_criterio"]
            )

            .drop_duplicates()

        )

    # ==================================================
    # VARIABLES CALCULADAS
    # ==================================================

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
            lambda x:
            "Sí"
            if x.strip() == "0"
            else "No"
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

    # ==================================================
    # RESUMEN
    # ==================================================

    st.info(
        f"""
Perfil seleccionado: {perfil}

Programas asociados al perfil: {len(programas_productor)}

Programas asociados al destino: {len(programas_destino)}

Programas compatibles: {len(programas_validos)}
"""
    )

    # ==================================================
    # UNA TARJETA POR PROGRAMA
    # ==================================================

    programas_unicos = sorted(
        df_view["nombrePrograma"]
        .dropna()
        .unique()
    )

    st.success(
        f"Se encontraron "
        f"{len(programas_unicos)} "
        f"programas compatibles."
    )

    for programa in programas_unicos:

        tmp = df_view[
            df_view["nombrePrograma"]
            == programa
        ]

        with st.container(border=True):

            st.subheader(programa)

            # ------------------------------------
            # Subsidio
            # ------------------------------------

            tiene_subsidio = (
                tmp["Tiene Subsidio"]
                .any()
            )

            subsidio_territorial = (
                tmp["Subsidio Territorial"]
                .iloc[0]
            )

            puntos = (
                tmp["PUNTOS DE SUBSIDIO"]
                .dropna()
                .unique()
            )

            puntos_txt = (
                "NO"
                if len(puntos) == 0
                else ", ".join(
                    map(str, puntos)
                )
            )

            c1, c2, c3 = st.columns(3)

            with c1:

                st.metric(
                    "Subsidio",
                    "Sí"
                    if tiene_subsidio
                    else "No"
                )

            with c2:

                st.metric(
                    "Subsidio territorial",
                    subsidio_territorial
                )

            with c3:

                st.metric(
                    "Puntos subsidio",
                    puntos_txt
                )

            # ------------------------------------
            # Tasas
            # ------------------------------------

            tasa_int_min = (
                tmp["TASA DE INTERÉS"]
                .min()
            )

            tasa_int_max = (
                tmp["TASA DE INTERÉS"]
                .max()
            )

            tasa_red_min = (
                tmp["TASA DE REDESCUENTO"]
                .min()
            )

            tasa_red_max = (
                tmp["TASA DE REDESCUENTO"]
                .max()
            )

            base_interes = (
                tmp["TASA BASE DE INTERES"]
                .dropna()
                .iloc[0]
            )

            base_redescuento = (
                tmp["TASA BASE REDESCUENTO"]
                .dropna()
                .iloc[0]
            )

            cc1, cc2, cc3 = st.columns(3)

            with cc1:

                st.write(
                    "**Tasa de interés**"
                )

                st.write(
                    f"{base_interes}: "
                    f"{tasa_int_min} a {tasa_int_max}"
                )

            with cc2:

                st.write(
                    "**Tasa redescuento**"
                )

                st.write(
                    f"{base_redescuento}: "
                    f"{tasa_red_min} a {tasa_red_max}"
                )

            with cc3:

                tipos = (
                    tmp["TIPO DE TASA"]
                    .dropna()
                    .unique()
                )

                st.write(
                    "**Tipo de tasa**"
                )

                st.write(
                    ", ".join(
                        map(str, tipos)
                    )
                )

            # ------------------------------------
            # Plazos
            # ------------------------------------

            plazo_min = (
                tmp["PLAZOS EN MESES"]
                .min()
            )

            plazo_max = (
                tmp["PLAZOS EN MESES"]
                .max()
            )

            st.write(
                f"**Plazo (meses):** "
                f"{plazo_min} a {plazo_max}"
            )

            reconoc = (
                tmp[
                    "PERIODO DE RECONOCIMIENTO"
                ]
                .dropna()
                .unique()
            )

            if len(reconoc) > 0:

                st.write(
                    "**Periodo de reconocimiento:**"
                )

                st.write(
                    ", ".join(
                        map(str, reconoc)
                    )
                )

    # ==================================================
    # RESULTADOS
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

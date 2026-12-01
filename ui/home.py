import streamlit as st


def seleccionar_productor(tipo):

    st.session_state.tipo_productor = tipo
    st.session_state.pantalla = "perfil"

    st.rerun()


def render_home(
    df_agd,
    df_productor,
    df_prog_dest,
    df_prog_prod,
    df_prog_tasa
):
    print(df_agd.columns.tolist())
    # ==================================================
    # ENCABEZADO
    # ==================================================

    col1, col2 = st.columns([1, 4])

    with col1:

        st.image(
            "https://www.finagro.com.co/sites/default/files/logo-front-finagro.png",
            width=180
        )

    with col2:

        st.markdown(
            """
            <h1 class="main-title">
                Ruta de Navegación del Portafolio FINAGRO
            </h1>

            <div class="sub-title">
                Descubra las alternativas de financiación,
                subsidios, garantías e incentivos disponibles
                mediante un recorrido guiado.
            </div>
            """,
            unsafe_allow_html=True
        )

    # ==================================================
    # BIENVENIDA
    # ==================================================

    st.info(
        """
        🌱 Bienvenido a Ruta FINAGRO.

        Explore el portafolio de programas de financiación,
        identifique alternativas compatibles con su perfil
        y descubra líneas de crédito, subsidios, garantías
        y beneficios disponibles.
        """
    )

    # ==================================================
    # MÉTRICAS
    # ==================================================

    m1, m2, m3, m4 = st.columns(4)

    with m1:

        st.metric(
            "Programas",
            df_prog_dest["nombrePrograma"].nunique()
        )

    with m2:

        st.metric(
            "Actividades financiables",
            df_agd["Actividad financiable"].nunique()
        )

    with m3:

        st.metric(
            "Destinos",
            df_agd["Destino"].nunique()
        )

    with m4:

        st.metric(
            "Perfiles",
            df_productor[
                "DES_SUB_TIPO_PRODUCTOR"
            ].nunique()
        )

    st.divider()

    # ==================================================
    # CLASIFICACIONES
    # ==================================================

    st.markdown(
        "## Seleccione la clasificación del productor"
    )

    clasificaciones = (
        df_productor[
            "DES_CLASIFICACION_PRODUCTOR"
        ]
        .dropna()
        .unique()
        .tolist()
    )

    clasificaciones = [
        c
        for c in clasificaciones
        if c != "NO INFORMADO"
    ]

    orden = [
        "PEQUEÑO INGRESOS BAJOS",
        "PEQUEÑO",
        "MEDIANO",
        "GRANDE",
        "OTROS PRODUCTORES"
    ]

    clasificaciones = [
        x
        for x in orden
        if x in clasificaciones
    ]

    cols = st.columns(len(clasificaciones))

    descripcion = {

        "PEQUEÑO INGRESOS BAJOS":
            """
            Productores con ingresos bajos
            que cuentan con beneficios e
            incentivos diferenciales.
            """,

        "PEQUEÑO":
            """
            Productores rurales con acceso
            a programas especializados,
            subsidios y garantías FAG.
            """,

        "MEDIANO":
            """
            Alternativas para crecimiento,
            modernización e incremento
            de productividad.
            """,

        "GRANDE":
            """
            Soluciones para proyectos
            empresariales y agroindustriales
            de gran escala.
            """,
        "OTROS PRODUCTORES":
        """
        Asociaciones, cooperativas,
        organizaciones de productores,
        entes territoriales y otros
        esquemas de financiación colectiva.
        """,
    }

    iconos = {

        "PEQUEÑO INGRESOS BAJOS": "🌿",
        "PEQUEÑO": "🌱",
        "MEDIANO": "🚜",
        "GRANDE": "🏭",
        "OTROS PRODUCTORES": "🤝",
    }

    for i, clasificacion in enumerate(clasificaciones):

        perfiles = (
            df_productor.loc[
                df_productor[
                    "DES_CLASIFICACION_PRODUCTOR"
                ] == clasificacion,
                "DES_SUB_TIPO_PRODUCTOR"
            ]
            .dropna()
            .nunique()
        )

        with cols[i]:

            with st.container(border=True):

                st.subheader(
                    f"{iconos.get(clasificacion,'📌')} {clasificacion}"
                )

                st.write(
                    descripcion.get(
                        clasificacion,
                        ""
                    )
                )

                st.metric(
                    "Perfiles disponibles",
                    perfiles
                )

            st.button(
                f"Explorar {clasificacion}",
                use_container_width=True,
                key=f"btn_{clasificacion}",
                on_click=seleccionar_productor,
                args=(clasificacion,)
            )

    st.divider()

    # ==================================================
    # CÓMO FUNCIONA
    # ==================================================

    st.markdown(
        """
        #
        **1.** Seleccione la clasificación del productor.

        **2.** Seleccione el perfil específico.

        **3.** Seleccione la actividad financiable.

        **4.** Seleccione línea de crédito.

        **5.** Seleccione grupo y destino.

        **6.** Consulte los programas compatibles.

        **7.** Revise tasas, subsidios, FAG y condiciones.

        **8.** Descargue el resultado final en Excel.
        """
    )

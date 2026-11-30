import streamlit as st


def seleccionar_productor(tipo):

    st.session_state.tipo_productor = tipo
    st.session_state.pantalla = "perfil"

    st.rerun()


def render_home(df):

    # ==========================
    # ENCABEZADO
    # ==========================

    col1, col2 = st.columns([1, 3])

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

    # ==========================
    # MENSAJE BIENVENIDA
    # ==========================

    st.info(
        """
        🌱 Bienvenido a Ruta FINAGRO.

        Explore el portafolio de programas de financiación,
        identifique alternativas con subsidio y descubra
        opciones adaptadas a su perfil productivo.
        """
    )

    # ==========================
    # MÉTRICAS
    # ==========================

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "Programas",
            df["PROGRAMA"].nunique()
        )

    with m2:
        st.metric(
            "Categorías",
            df["CATEGORIA"].nunique()
        )

    with m3:
        st.metric(
            "Destinos",
            df["DESTINO"].nunique()
        )

    with m4:
        st.metric(
            "Con subsidio",
            df.loc[
                df["SUBSIDIO"] == "Sí",
                "PROGRAMA"
            ].nunique()
        )

    st.divider()

    # ==========================
    # PRODUCTORES
    # ==========================

    st.markdown(
        "## Seleccione el tipo de productor"
    )

    c1, c2, c3 = st.columns(3)

    # --------------------------------
    # PEQUEÑO PRODUCTOR
    # --------------------------------

    with c1:
    
        with st.container(border=True):
    
            st.subheader("🌱 Pequeño Productor")
    
            st.write(
                """
                Programas orientados a pequeños productores
                rurales con acceso potencial a subsidios,
                incentivos y garantías FAG.
                """
            )
    
            st.caption("Perfiles disponibles")
    
            st.write("✅ Mujer Rural")
            st.write("✅ Joven Rural")
            st.write("✅ Campesino")
            st.write("✅ General")
    
        st.button(
            "Explorar Pequeño Productor",
            use_container_width=True,
            key="pp",
            on_click=seleccionar_productor,
            args=("Pequeño Productor",)
        )
    # --------------------------------
    # MEDIANO PRODUCTOR
    # --------------------------------

    with c2:
        with st.container(border=True):
    
            st.subheader("🚜 Mediano Productor")
    
            st.write(
                """
                Alternativas diseñadas para fortalecer
                productividad, modernización,
                crecimiento e inversión.
                """
            )
    
            st.caption("Perfiles disponibles")
    
            st.write("✅ Mujer Rural")
            st.write("✅ Joven Rural")
            st.write("✅ Campesino")
            st.write("✅ General")
   

        st.button(
            "Explorar Mediano Productor",
            use_container_width=True,
            key="mp",
            on_click=seleccionar_productor,
            args=("Mediano Productor",)
        )

    # --------------------------------
    # GRAN PRODUCTOR
    # --------------------------------

    with c3:

        st.markdown(
            """
            <div class="card-home">

                <h3></h3>

                <p>
                Soluciones financieras para proyectos
                empresariales, agroindustriales
                y de gran escala.
                </p>

                <hr>

                <b>Perfiles disponibles:</b>

                <ul>
                    <li>Mujer Rural</li>
                    <li>Joven Rural</li>
                    <li>Campesino</li>
                    <li>General</li>
                </ul>

            </div>
            """,
            unsafe_allow_html=True
        )
        with st.container(border=True):
    
            st.subheader("🏭 Gran Productor")
    
            st.write(
                """
                Soluciones financieras para proyectos
                empresariales, agroindustriales
                y de gran escala.
                """
            )
    
            st.caption("Perfiles disponibles")
    
            st.write("✅ Mujer Rural")
            st.write("✅ Joven Rural")
            st.write("✅ Campesino")
            st.write("✅ General")
   
        st.button(
            "Explorar Gran Productor",
            use_container_width=True,
            key="gp",
            on_click=seleccionar_productor,
            args=("Gran Productor",)
        )

    st.divider()

    # ==========================
    # CÓMO FUNCIONA
    # ==========================

    st.markdown(
        """
        ## ¿Cómo funciona?

        **1.** Seleccione el tipo de productor.

        **2.** Seleccione el perfil específico.

        **3.** Indique qué desea financiar.

        **4.** Explore alternativas con y sin subsidio.

        **5.** Obtenga un resumen de los programas compatibles.
        """
    )

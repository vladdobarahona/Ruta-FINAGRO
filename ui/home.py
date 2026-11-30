import streamlit as st


def seleccionar_productor(tipo):

    st.session_state.tipo_productor = tipo
    st.session_state.pantalla = "perfil"

    st.rerun()


def render_home():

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
                subsidios y programas FINAGRO mediante un
                recorrido guiado.
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # AQUÍ
    st.info(
        """
        🌱 Bienvenido a Ruta FINAGRO.
    
        Navegue por el portafolio y descubra alternativas de financiación,
        subsidios, incentivos y programas disponibles para su tipo de productor.
        """
    )
    
    # MÉTRICAS AQUÍ
    m1, m2, m3, m4 = st.columns(4)
    
    m1.metric(
        "Programas",
        "9"
    )
    
    m2.metric(
        "Categorías",
        "4"
    )
    
    m3.metric(
        "Destinos",
        "19"
    )
    
    m4.metric(
        "Con subsidio",
        "5"
    )
    
    st.divider()

    st.markdown(
        """
        ### Seleccione el tipo de productor
        """
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.markdown(
            """
            <div class="card-home">
                <h3>🌱 Pequeño Productor</h3>
        
                <ul>
                    <li>Mujer Rural</li>
                    <li>Joven Rural</li>
                    <li>Campesino</li>
                    <li>General</li>
                </ul>
        
                <p>
                Acceda a programas con subsidio,
                incentivos y garantías FAG.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


        st.button(
            "Ver alternativas PP",
            use_container_width=True,
            key="pp",
            on_click=seleccionar_productor,
            args=("Pequeño Productor",)
        )

    with c2:

        st.markdown(
            """
            <div class="card-home">
                <h3>🚜 Mediano Productor</h3>

                <ul>
                    <li>Mujer Rural</li>
                    <li>Joven Rural</li>
                    <li>Campesino</li>
                    <li>General</li>
                </ul>
        
                <p>
                Acceda a programas con subsidio,
                incentivos y garantías FAG.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "Ver alternativas MP",
            use_container_width=True,
            key="mp",
            on_click=seleccionar_productor,
            args=("Mediano Productor",)
        )

    with c3:

        st.markdown(
            """
            <div class="card-home">
                <h3>🏭 Gran Productor</h3>

                <ul>
                    <li>Mujer Rural</li>
                    <li>Joven Rural</li>
                    <li>Campesino</li>
                    <li>General</li>
                </ul>
        
                <p>
                Acceda a programas con subsidio,
                incentivos y garantías FAG.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "Ver alternativas GP",
            use_container_width=True,
            key="gp",
            on_click=seleccionar_productor,
            args=("Gran Productor",)
        )

    st.divider()

    st.markdown(
        """
        ### ¿Cómo funciona?

        1. Seleccione el tipo de productor.

        2. Seleccione su perfil específico.

        3. Indique qué desea financiar.

        4. Explore programas con y sin subsidio.

        5. Obtenga un resumen del recorrido.
        """
    )

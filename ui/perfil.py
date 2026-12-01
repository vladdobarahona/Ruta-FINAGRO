import streamlit as st

S = st.session_state


def render_perfil(df_productor, df_prog_prod):

    st.title("Perfil del productor")

    st.badge(S.tipo_productor)

    # ==================================================
    # PERFILES VIGENTES
    # ==================================================

    perfiles_vigentes = set(

        df_prog_prod[
            "NOMBRE TIPO DE PRODUCTOR Ó AGRUPACIÓN"
        ]

        .dropna()
        .astype(str)
        .str.strip()

        .unique()
    )

    perfiles = (

        df_productor.loc[

            df_productor[
                "DES_CLASIFICACION_PRODUCTOR"
            ]
            .astype(str)
            .str.strip()

            ==

            str(S.tipo_productor).strip(),

            "DES_SUB_TIPO_PRODUCTOR"

        ]

        .dropna()
        .astype(str)
        .str.strip()

        .unique()

        .tolist()
    )

    perfiles = sorted(
        set(perfiles)
        .intersection(perfiles_vigentes)
    )

    if len(perfiles) == 0:

        st.warning(
            """
            No existen perfiles vigentes para la
            clasificación seleccionada.
            """
        )

        if st.button(
            "⬅ Volver",
            use_container_width=True
        ):
            S.pantalla = "home"
            st.rerun()

        return

    st.info(
        f"Perfiles vigentes encontrados: {len(perfiles)}"
    )

    perfil = st.selectbox(
        "Seleccione el perfil",
        perfiles,
        key="perfil_seleccion"
    )

    # ==================================================
    # BOTONES
    # ==================================================

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "⬅ Volver",
            use_container_width=True
        ):
            S.pantalla = "home"
            st.rerun()

    with col2:

        if st.button(
            "Continuar ➡",
            use_container_width=True,
            type="primary"
        ):
            S.perfil = perfil
            S.pantalla = "destino"
            st.rerun()

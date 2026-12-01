import streamlit as st

S = st.session_state


def render_perfil(df_productor):

    st.title("Perfil del productor")

    st.caption(
        f"Clasificación seleccionada: {S.tipo_productor}"
    )

    perfiles = (
        df_productor.loc[
            df_productor["DES_CLASIFICACION_PRODUCTOR"]
            == S.tipo_productor,
            "DES_SUB_TIPO_PRODUCTOR"
        ]
        .dropna()
        .sort_values()
        .unique()
        .tolist()
    )

    perfil = st.selectbox(
        "Seleccione el perfil",
        perfiles,
        key="perfil_seleccion"
    )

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
            use_container_width=True
        ):
            S.perfil = perfil
            S.pantalla = "destino"
            st.rerun()

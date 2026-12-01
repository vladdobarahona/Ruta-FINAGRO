import streamlit as st

S = st.session_state


def render_perfil(df_productor):

    st.title("Perfil del productor")

    tipo_productor = S.tipo_productor

    perfiles = (
        df_productor.loc[
            df_productor["DES_CLASIFICACION_PRODUCTOR"] == tipo_productor,
            "DES_SUB_TIPO_PRODUCTOR"
        ]
        .dropna()
        .sort_values()
        .unique()
        .tolist()
    )

    perfil = st.selectbox(
        "Seleccione su perfil",
        perfiles
    )

    if st.button("Continuar"):
        S.perfil = perfil
        S.pantalla = "destino"
        st.rerun()

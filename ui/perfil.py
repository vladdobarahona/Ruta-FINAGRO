import streamlit as st


def render_perfil(df_productor):

    st.subheader("1️⃣ Perfil del productor")

    clasificacion = st.radio(
        "Seleccione la clasificación",
        options=["PP", "MP", "GP"],
        horizontal=True,
        key="clasificacion"
    )

    perfiles = (
        df_productor[
            df_productor["DES_CLASIFICACION_PRODUCTOR"]
            == clasificacion
        ]["DES_SUB_TIPO_PRODUCTOR"]
        .dropna()
        .sort_values()
        .unique()
        .tolist()
    )

    perfil = st.selectbox(
        "Perfil",
        perfiles,
        key="perfil"
    )

    return clasificacion, perfil

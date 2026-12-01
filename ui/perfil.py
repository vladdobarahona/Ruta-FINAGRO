import streamlit as st


def render_perfil(df_productor):

    st.subheader("1️⃣ Perfil del productor")

    clasificaciones = (
        df_productor["DES_CLASIFICACION_PRODUCTOR"]
        .dropna()
        .sort_values()
        .unique()
        .tolist()
    )

    clasificacion = st.selectbox(
        "Clasificación",
        clasificaciones,
        key="clasificacion"
    )

    perfiles = (
        df_productor.loc[
            df_productor["DES_CLASIFICACION_PRODUCTOR"] == clasificacion,
            "DES_SUB_TIPO_PRODUCTOR"
        ]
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

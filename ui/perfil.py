import streamlit as st


def render_perfil(df_productor, clasificacion):

    st.subheader("Perfil del productor")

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
        "Seleccione su perfil",
        perfiles,
        key="perfil"
    )

    return perfil

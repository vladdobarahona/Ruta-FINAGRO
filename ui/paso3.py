import streamlit as st

from config import COL
from utils.exportacion import botones_exportar


def render_paso3(S):

    st.subheader("✅ Resumen de la ruta")

    st.success(
        f"Clasificación seleccionada: {S.grupo}"
    )

    if S.sel is None or len(S.sel) == 0:

        st.warning(
            "No existen productos seleccionados."
        )

    else:

        st.metric(
            "Productos encontrados",
            f"{len(S.sel):,}"
        )

        tabla = (
            S.sel
            .sort_values(COL["tasa_cliente"])
            .reset_index(drop=True)
        )

        st.dataframe(
            tabla,
            use_container_width=True,
            hide_index=True
        )

        botones_exportar(
            tabla,
            "paso3"
        )

    if st.button("⬅ Regresar"):

        S.step = 2
        st.rerun()

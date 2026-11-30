import streamlit as st
import pandas as pd


def render_resumen():

    st.subheader("✅ Resumen de la Ruta FINAGRO")

    st.markdown("### Perfil seleccionado")

    st.write(
        f"**Tipo Productor:** "
        f"{st.session_state.tipo_productor}"
    )

    st.write(
        f"**Perfil:** "
        f"{st.session_state.perfil}"
    )

    st.write(
        f"**Categoría:** "
        f"{st.session_state.categoria}"
    )

    st.write(
        f"**Destino:** "
        f"{st.session_state.destino}"
    )

    st.divider()

    programas = st.session_state.programas

    if programas is not None and not programas.empty:

        st.markdown("### Programas identificados")

        st.dataframe(
            programas[
                [
                    "PROGRAMA",
                    "SUBSIDIO",
                    "PUNTOS_SUBSIDIO",
                    "TASA_REDESCUENTO",
                    "FAG",
                    "VIGENCIA"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        from io import BytesIO
        import pandas as pd
        buffer = BytesIO()

        with pd.ExcelWriter(
            buffer,
            engine="openpyxl"
        ) as writer:
        
            programas.to_excel(
                writer,
                sheet_name="Ruta FINAGRO",
                index=False
            )
        
        st.download_button(
            "⬇ Descargar resultados en Excel",
            data=buffer.getvalue(),
            file_name="ruta_finagro.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    st.divider()

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "programas"
            st.rerun()

    with c2:

        if st.button("🏠 Inicio"):

            st.session_state.pantalla = "home"

            st.session_state.tipo_productor = None
            st.session_state.perfil = None
            st.session_state.categoria = None
            st.session_state.destino = None
            st.session_state.programas = pd.DataFrame()

            st.rerun()

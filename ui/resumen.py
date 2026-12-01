import pandas as pd
import streamlit as st

from io import BytesIO
from datetime import datetime
from zoneinfo import ZoneInfo


def render_resumen():

    st.subheader("✅ Resumen de la Ruta FINAGRO")

    # ==================================================
    # DATOS DE LA CONSULTA
    # ==================================================

    fecha_consulta = datetime.now(
        ZoneInfo("America/Bogota")
    ).strftime(
        "%Y-%m-%d %H:%M:%S COT"
    )
    datos_consulta = pd.DataFrame({

        "Campo": [

            "Fecha consulta",
            "Tipo Productor",
            "Perfil",
            "Actividad financiable",
            "Línea de crédito",
            "Grupo",
            "Destino"

        ],

        "Valor": [

            fecha_consulta,
            st.session_state.tipo_productor,
            st.session_state.perfil,
            st.session_state.actividad,
            st.session_state.linea_credito,
            st.session_state.grupo,
            st.session_state.destino

        ]

    })

    st.markdown("### Información de la consulta")

    st.dataframe(
        datos_consulta,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==================================================
    # PROGRAMAS
    # ==================================================

    programas = st.session_state.programas

    if (
        programas is not None
        and isinstance(programas, pd.DataFrame)
        and not programas.empty
    ):

        st.markdown("### Programas identificados")

        columnas_mostrar = [

            c for c in [

                "NOMBRE TIPO DE PRODUCTOR Ó AGRUPACIÓN",
                "nombrePrograma",
                "VALOR MAXIMO DE SUBSIDIO POR BENEFICIARIO",
                "PERIODO DE RECONOCIMIENTO",
                "PLAZOS EN MESES",
                "TIPO DE TASA",
                "PUNTOS DE SUBSIDIO",
                "Tiene Subsidio",
                "Subsidio Territorial",
                "Tasa Interés Final",
                "Tasa Redescuento Final"

            ]

            if c in programas.columns

        ]

        st.dataframe(
            programas[columnas_mostrar],
            use_container_width=True,
            hide_index=True
        )

        # ==================================================
        # EXPORTAR EXCEL
        # ==================================================

        buffer = BytesIO()

        with pd.ExcelWriter(
            buffer,
            engine="openpyxl"
        ) as writer:

            datos_consulta.to_excel(
                writer,
                sheet_name="Consulta",
                index=False
            )

            programas[columnas_mostrar].to_excel(
                writer,
                sheet_name="Programas",
                index=False
            )

        st.download_button(
            "⬇ Descargar resultados en Excel",
            data=buffer.getvalue(),
            file_name="ruta_finagro.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:

        st.warning(
            "No existen programas para exportar."
        )

    st.divider()

    # ==================================================
    # BOTONES
    # ==================================================

    c1, c2 = st.columns(2)

    with c1:

        if st.button(
            "⬅ Volver",
            use_container_width=True
        ):

            st.session_state.pantalla = "programas"
            st.rerun()

    with c2:

        if st.button(
            "🏠 Inicio",
            use_container_width=True
        ):

            st.session_state.pantalla = "home"

            st.session_state.tipo_productor = None
            st.session_state.perfil = None

            st.session_state.actividad = None
            st.session_state.linea_credito = None
            st.session_state.grupo = None
            st.session_state.destino = None

            st.session_state.programas = pd.DataFrame()

            st.rerun()

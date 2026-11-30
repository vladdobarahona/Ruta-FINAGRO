import streamlit as st
import plotly.express as px

from config import COL
from utils.helpers import etiqueta
from utils.exportacion import botones_exportar


def render_paso2(S, df):

    grupo = S.grupo

    st.subheader(f"🔎 2. Productos disponibles para {grupo}")

    sub = df[df[COL["grupo"]] == grupo].copy()

    if sub.empty:
        st.warning(
            f"No existen registros para '{grupo}' "
            "en la base cargada."
        )
        return

    c1, c2, c3 = st.columns(3)

    segmento = c1.multiselect(
        "Segmento",
        sorted(sub[COL["segmento"]].dropna().unique())
    )

    inversion = c2.multiselect(
        "Inversión",
        sorted(sub[COL["inversion"]].dropna().unique())
    )

    recurso = c3.multiselect(
        "Recurso",
        sorted(sub[COL["recurso"]].dropna().unique())
    )

    if segmento:
        sub = sub[sub[COL["segmento"]].isin(segmento)]

    if inversion:
        sub = sub[sub[COL["inversion"]].isin(inversion)]

    if recurso:
        sub = sub[sub[COL["recurso"]].isin(recurso)]

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Productos",
        f"{len(sub):,}"
    )

    if len(sub):

        m2.metric(
            "Mejor tasa cliente",
            f"{sub[COL['tasa_cliente']].min():.2f}%"
        )

        m3.metric(
            "Promedio tasa cliente",
            f"{sub[COL['tasa_cliente']].mean():.2f}%"
        )

        tabs = st.tabs(
            [
                "🏆 Ranking",
                "📊 Segmentos",
                "🌞 Sunburst",
                "📋 Tabla"
            ]
        )

        with tabs[0]:

            top = (
                sub.assign(opcion=etiqueta(sub))
                .sort_values(COL["tasa_cliente"])
                .head(15)
            )

            fig = px.bar(
                top,
                x=COL["tasa_cliente"],
                y="opcion",
                orientation="h",
                color=COL["segmento"]
            )

            fig.update_yaxes(
                autorange="reversed"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with tabs[1]:

            resumen = (
                sub.groupby(COL["segmento"])
                .agg(
                    productos=(COL["grupo"], "size"),
                    tasa_promedio=(COL["tasa_cliente"], "mean")
                )
                .reset_index()
            )

            fig = px.bar(
                resumen,
                x=COL["segmento"],
                y="tasa_promedio",
                color="productos"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                resumen,
                use_container_width=True,
                hide_index=True
            )

        with tabs[2]:

            tmp = sub.copy()

            for c in [
                COL["segmento"],
                COL["inversion"],
                COL["recurso"]
            ]:
                tmp[c] = tmp[c].fillna("Sin información")

            fig = px.sunburst(
                tmp,
                path=[
                    COL["segmento"],
                    COL["inversion"],
                    COL["recurso"]
                ],
                color=COL["tasa_cliente"],
                color_continuous_scale="RdYlGn_r"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with tabs[3]:

            tabla = (
                sub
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
                "paso2"
            )

    c1, c2 = st.columns(2)

    if c1.button("⬅ Volver"):

        S.step = 1
        st.rerun()

    if c2.button(
        "Continuar ➡",
        type="primary"
    ):

        S.sel = sub.copy()
        S.step = 3
        st.rerun()

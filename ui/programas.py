import streamlit as st


def render_programas(df):

    st.subheader("📋 Programas compatibles")

    tmp = df.copy()

    tmp = tmp[
        (tmp["TIPO_PRODUCTOR"] == st.session_state.tipo_productor)
        &
        (tmp["PERFIL"] == st.session_state.perfil)
        &
        (tmp["CATEGORIA"] == st.session_state.categoria)
        &
        (tmp["DESTINO"] == st.session_state.destino)
    ]

    con_subsidio = tmp[
        tmp["SUBSIDIO"] == "Sí"
    ]

    sin_subsidio = tmp[
        tmp["SUBSIDIO"] == "No"
    ]

    st.success(
        f"Se encontraron {len(tmp)} alternativas compatibles."
    )

    tab1, tab2 = st.tabs(
        [
            "🟢 Con Subsidio",
            "🔵 Sin Subsidio"
        ]
    )

    with tab1:

        for _, r in con_subsidio.iterrows():

            st.markdown(
                f"""
                <div class='card-verde'>
                <h4>{r['PROGRAMA']}</h4>
                <p>
                Subsidio: {r['PUNTOS_SUBSIDIO']} puntos<br>
                Tasa: {r['TASA_REDESCUENTO']}<br>
                FAG: {r['FAG']}<br>
                Vigencia: {r['VIGENCIA']}
                </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    with tab2:

        for _, r in sin_subsidio.iterrows():

            st.markdown(
                f"""
                <div class='card-azul'>
                <h4>{r['PROGRAMA']}</h4>
                <p>
                Subsidio: No<br>
                Tasa: {r['TASA_REDESCUENTO']}<br>
                FAG: {r['FAG']}<br>
                Vigencia: {r['VIGENCIA']}
                </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.session_state.programas = tmp.copy()

    c1, c2 = st.columns(2)

    with c1:

        if st.button("⬅ Volver"):

            st.session_state.pantalla = "destino"
            st.rerun()

    with c2:

        if st.button(
            "Generar resumen ➡",
            type="primary"
        ):

            st.session_state.pantalla = "resumen"
            st.rerun()

from io import BytesIO

import pandas as pd
import streamlit as st

from config import COL


def botones_exportar(df, key):

    datos = df.sort_values(COL["tasa_cliente"])

    st.caption(f"Se exportan {len(datos):,} registros")

    c1, c2 = st.columns(2)

    c1.download_button(
        "⬇ CSV",
        datos.to_csv(index=False).encode("utf-8-sig"),
        "ruta_finagro.csv",
        "text/csv",
        key=f"csv_{key}",
        use_container_width=True,
    )

    buffer = BytesIO()

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        datos.to_excel(
            writer,
            index=False,
            sheet_name="Resultados",
        )

    c2.download_button(
        "⬇ Excel",
        buffer.getvalue(),
        "ruta_finagro.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key=f"xlsx_{key}",
        use_container_width=True,
    )

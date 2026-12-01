from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent

@st.cache_data
def cargar_actividad_grupo_destino():

    df = pd.read_excel(
        BASE / "actividad_grupo_destino.xlsx",
        engine="openpyxl"
    )

    df["cod_destino"] = (
        df["DES_DESTINO_CREDITO_AGR"]
        .astype(str)
        .str[:6]
    )

    df = df.rename(
        columns={
            "ACTIVIDAD_FINANCIABLE": "Actividad financiable",
            "DES_LINEA_CREDITO": "Línea de crédito",
            "DES_GRUPO": "Grupo",
            "DES_DESTINO_CREDITO_AGR": "Destino",
        }
    )

    return df.fillna("").to_dict(orient="records")

@st.cache_data
def cargar_programa_destino():

    df = pd.read_excel(
        BASE / "programa_destino.xlsx",
        engine="openpyxl"
    )

    return df.fillna("").to_dict(orient="records")

@st.cache_data
def cargar_programa_productor():

    df = pd.read_excel(
        BASE / "programa_productor.xlsx",
        engine="openpyxl"
    )

    return df.fillna("").to_dict(orient="records")

@st.cache_data
def cargar_programa_tasa():

    df = pd.read_excel(
        BASE / "programa_tasa.xlsx",
        engine="openpyxl"
    )

    return df.fillna("").to_dict(orient="records")

@st.cache_data
def cargar_productor_subtipo():

    df = pd.read_excel(
        BASE / "productor_subtipo.xlsx",
        engine="openpyxl"
    )

    return df.fillna("").to_dict(orient="records")

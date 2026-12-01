from pathlib import Path
import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent


@st.cache_data
def cargar_actividad_grupo_destino():

    df = pd.read_excel(
        BASE / "actividad_grupo_destino.xlsx"
    )

    df.columns = df.columns.str.strip()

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
            "DES_DESTINO_CREDITO_AGR": "Destino"
        }
    )

    return df


@st.cache_data
def cargar_programa_destino():

    df = pd.read_excel(
        BASE / "programa_destino.xlsx"
    )

    df["cod_destino"] = (
        df["cod_destino"]
        .apply(lambda x: str(x).replace(".0", "").strip())
    )

    return df


@st.cache_data
def cargar_programa_productor():
    return pd.read_excel(
        BASE / "programa_productor.xlsx"
    )


@st.cache_data
def cargar_programa_tasa():
    return pd.read_excel(
        BASE / "programa_tasa.xlsx"
    )


@st.cache_data
def cargar_productor_subtipo():

    df = pd.read_excel(
        BASE / "productor_subtipo.xlsx"
    )

    df["DES_CLASIFICACION_PRODUCTOR"] = (
        df["DES_CLASIFICACION_PRODUCTOR"]
        .astype(str)
        .str.strip()
        .replace({
            "NO APLICA": "OTROS PRODUCTORES"
        })
    )

    return df

from pathlib import Path
import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent


@st.cache_data
def cargar_actividad_grupo_destino():
    df = pd.read_excel(
        BASE / "actividad_grupo_destino.xlsx"
    )

    df["cod_destino"] = (
        df["DES_DESTINO_CREDITO_AGR"]
        .astype(str)
        .str[:6]
    )

    return df


@st.cache_data
def cargar_programa_destino():
    return pd.read_excel(
        BASE / "programa_destino.xlsx",
        dtype={"cod_destino": str}
    )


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
    return pd.read_excel(
        BASE / "productor_subtipo.xlsx"
    )

from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent


def cargar_actividad_grupo_destino():

    df = pd.read_excel(
        BASE / "actividad_grupo_destino.xlsx"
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
            "DES_DESTINO_CREDITO_AGR": "Destino"
        }
    )

    return df
    
def cargar_programa_destino():

    return pd.read_excel(
        BASE / "programa_destino.xlsx"
    )


def cargar_programa_productor():

    return pd.read_excel(
        BASE / "programa_productor.xlsx"
    )


def cargar_programa_tasa():

    return pd.read_excel(
        BASE / "programa_tasa.xlsx"
    )

def cargar_productor_subtipo():

    return pd.read_excel(
        BASE / "productor_subtipo.xlsx"
    )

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

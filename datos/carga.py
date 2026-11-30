import pandas as pd
import numpy as np

from streamlit import cache_data

from config import COL


@cache_data
def load_data(file=None):

    if file is not None:

        if file.name.endswith(".xlsx"):
            return pd.read_excel(file)

        try:
            return pd.read_csv(file, encoding="utf-8")
        except UnicodeDecodeError:
            return pd.read_csv(file, encoding="latin-1")

    rng = np.random.default_rng(1)

    n = 200

    return pd.DataFrame(
        {
            COL["grupo"]:
                rng.choice(
                    [
                        "Pequeño Productor",
                        "Mediano Productor",
                        "Gran Productor",
                    ],
                    n,
                ),

            COL["segmento"]:
                rng.choice(
                    ["Programa A", "Programa B", "Programa C"],
                    n,
                ),

            COL["inversion"]:
                rng.choice(
                    ["Siembra", "Ganado", "Infraestructura"],
                    n,
                ),

            COL["recurso"]:
                rng.choice(
                    ["Capital de trabajo", "Inversión"],
                    n,
                ),

            COL["tasa_cliente"]:
                rng.uniform(5, 15, n).round(2),

            COL["tasa_banco"]:
                rng.uniform(3, 10, n).round(2),
        }
    )

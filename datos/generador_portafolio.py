import pandas as pd
import numpy as np

from config import PROGRAMAS_CON_SUBSIDIO
from config import PROGRAMAS_SIN_SUBSIDIO

def generar_df_portafolio():

    productores = {
        "Pequeño Productor": [
            "Mujer Rural PP",
            "Joven Rural PP",
            "Campesino PP",
            "Pequeño Productor General"
        ],

        "Mediano Productor": [
            "Mujer Rural MP",
            "Joven Rural MP",
            "Campesino MP",
            "Mediano Productor General"
        ],

        "Gran Productor": [
            "Mujer Rural GP",
            "Joven Rural GP",
            "Campesino GP",
            "Gran Productor General"
        ]
    }

    destinos = {
        "Maquinaria": [
            "Tractores",
            "Guadañas",
            "Riego y Drenaje",
            "Equipos de Ordeño",
            "Agricultura de Precisión"
        ],

        "Siembra": [
            "Papa",
            "Maíz",
            "Yuca",
            "Arroz",
            "Café",
            "Cacao"
        ],

        "Comercialización": [
            "Centro de Acopio",
            "Empaque",
            "Transporte",
            "Transformación Primaria"
        ],

        "Servicios de Apoyo": [
            "Asistencia Técnica",
            "Certificaciones",
            "Agricultura Digital",
            "Estudios de Suelo"
        ]
    }

    rng = np.random.default_rng(42)

    registros = []

    for tipo_productor, perfiles in productores.items():

        for perfil in perfiles:

            for categoria, lista_destinos in destinos.items():

                for destino in lista_destinos:

                    for programa in (
                        PROGRAMAS_CON_SUBSIDIO +
                        PROGRAMAS_SIN_SUBSIDIO
                    ):

                        subsidio = programa in PROGRAMAS_CON_SUBSIDIO

                        registros.append(
                            {
                                "TIPO_PRODUCTOR":
                                    tipo_productor,

                                "PERFIL":
                                    perfil,

                                "CATEGORIA":
                                    categoria,

                                "DESTINO":
                                    destino,

                                "PROGRAMA":
                                    programa,

                                "SUBSIDIO":
                                    "Sí"
                                    if subsidio
                                    else "No",

                                "PUNTOS_SUBSIDIO":
                                    rng.integers(2, 6)
                                    if subsidio
                                    else 0,

                                "TASA_REDESCUENTO":
                                    rng.choice(
                                        [
                                            "IBR - 3",
                                            "IBR - 2",
                                            "IBR - 1",
                                            "IBR",
                                            "IBR + 1"
                                        ]
                                    ),

                                "FAG":
                                    rng.choice(
                                        [
                                            "Sí",
                                            "No"
                                        ]
                                    ),

                                "VIGENCIA":
                                    rng.choice(
                                        [
                                            "2026",
                                            "2027"
                                        ]
                                    )
                            }
                        )

    return pd.DataFrame(registros)

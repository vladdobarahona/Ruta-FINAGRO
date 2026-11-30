from config import COL


def etiqueta(df):

    return (
        df[COL["segmento"]].astype(str)
        + " · "
        + df[COL["inversion"]].astype(str)
        + " · "
        + df[COL["recurso"]].astype(str)
    )

"""Clasificación de productores FINAGRO.

Funciones puras: sin Streamlit, sin scraping, sin variables globales.
Reciben el valor UVB como parámetro, así que se pueden importar desde cualquier app o notebook y probar de forma aislada.
"""


def umbrales(uvb: float) -> dict:
    return {
        "ingreso_bajo": 5302 * uvb,
        "ingreso_medio": 14844 * uvb,
        "ingreso_alto": 288402 * uvb,
        "activo_bajo": 47714 * uvb,
        "activo_medio": 530150 * uvb,
        "ingreso_mipyme": 101907 * uvb,
        "activo_mipyme": 47714 * uvb,
        "monto_bajo_mipyme": 712 * uvb,
        "monto_alto_mipyme": 2968 * uvb,
    }


def clasificar_productor(ingresos: float, activos: float, uvb: float) -> str:
    u = umbrales(uvb)
    if ingresos <= u["ingreso_bajo"] and activos <= u["activo_bajo"]:
        return "Pequeño Productor de Ingresos Bajos"
    if u["ingreso_bajo"] < ingresos <= u["ingreso_medio"] and activos <= u["activo_bajo"]:
        return "Pequeño Productor"
    if (
        (u["ingreso_medio"] < ingresos <= u["ingreso_alto"] and activos <= u["activo_medio"])
        or (ingresos <= u["ingreso_medio"] and u["activo_bajo"] < activos <= u["activo_medio"])
    ):
        return "Mediano Productor"
    return "Gran Productor"


def aplica_mipyme(ingresos: float, activos: float, monto: float | None, uvb: float) -> bool:
    if monto is None:
        return False
    u = umbrales(uvb)
    return (
        activos <= u["activo_mipyme"]
        and ingresos <= u["ingreso_mipyme"]
        and u["monto_bajo_mipyme"] < monto < u["monto_alto_mipyme"]
    )


def clasificar(ingresos: float, activos: float, monto: float | None, uvb: float) -> list[str]:
    """Devuelve la clasificación tradicional y, si aplica, MIPYMES Rurales."""
    resultado = [clasificar_productor(ingresos, activos, uvb)]
    if aplica_mipyme(ingresos, activos, monto, uvb):
        resultado.append("MIPYMES Rurales Microempresa")
    return resultado


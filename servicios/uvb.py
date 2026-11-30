import re
import requests

from bs4 import BeautifulSoup
from streamlit import cache_data


@cache_data(ttl=60 * 60 * 12)
def obtener_uvb():

    try:

        r = requests.get(
            "https://uvb.com.co/",
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30,
        )

        r.raise_for_status()

        soup = BeautifulSoup(r.text, "html.parser")

        contenedor = soup.select_one(
            "#genesis-content article > div > div:nth-of-type(1) > div:nth-of-type(1)"
        )

        if contenedor is None:
            raise ValueError("No fue posible encontrar el valor UVB")

        texto = contenedor.get_text("\n", strip=True).split("\n")

        titulo = texto[0]
        valor = texto[1]

        link = contenedor.find("a")

        return {
            "title": titulo,
            "value": valor,
            "uvb": int(re.sub(r"\D", "", valor)),
            "resolution_title": link.get_text(strip=True) if link else "",
            "resolution_url": link.get("href") if link else "",
            "origen": "Página web UVB",
        }

    except Exception as e:

        return {
            "title": "Valor UVB",
            "value": "$12.110",
            "uvb": 12110,
            "resolution_title": "Resolución MinHacienda",
            "resolution_url": "https://www.minhacienda.gov.co/",
            "origen": "Valor por defecto",
            "error": str(e)
        }

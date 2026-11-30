import streamlit as st

from config import *
from datos.carga import load_data
from servicios.uvb import obtener_uvb

from ui.estilos import aplicar_estilos
from ui.paso1 import render_paso1
from ui.paso2 import render_paso2
from ui.paso3 import render_paso3


st.set_page_config(
    page_title="Ruta FINAGRO",
    page_icon="🌱",
    layout="wide",
)

aplicar_estilos()

S = st.session_state

S.setdefault("step", 1)
S.setdefault("grupo", None)
S.setdefault("opciones", [])
S.setdefault("sel", None)

uvb_data = obtener_uvb()

with st.sidebar:
    archivo = st.file_uploader(
        "Base de productos",
        ["csv", "xlsx"]
    )

df = load_data(archivo)

if S.step == 1:
    render_paso1(S, uvb_data["uvb"])

elif S.step == 2:
    render_paso2(S, df)

else:
    render_paso3(S)

import streamlit as st

from datos.carga import (
    cargar_actividad_grupo_destino,
    cargar_programa_destino,
    cargar_programa_productor,
    cargar_programa_tasa,
)
import pandas as pd
from ui.estilos import aplicar_estilos

from ui.home import render_home
from ui.perfil import render_perfil
from ui.destino import render_destino
from ui.programas import render_programas
from ui.resumen import render_resumen


st.set_page_config(
    page_title="Ruta FINAGRO",
    page_icon="🌱",
    layout="wide"
)

aplicar_estilos()

df_portafolio = generar_df_portafolio()

S = st.session_state

S.setdefault("pantalla", "home")
S.setdefault("tipo_productor", None)
S.setdefault("perfil", None)
S.setdefault("categoria", None)
S.setdefault("destino", None)
S.setdefault("programas", pd.DataFrame())

if S.pantalla == "home":
    render_home(df_portafolio)

elif S.pantalla == "perfil":
    render_perfil()

elif S.pantalla == "destino":
    render_destino(df_portafolio)

elif S.pantalla == "programas":
    render_programas(df_portafolio)

elif S.pantalla == "resumen":
    render_resumen()

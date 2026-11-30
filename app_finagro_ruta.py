import streamlit as st
import pandas as pd

from datos.carga import (
    cargar_actividad_grupo_destino,
    cargar_programa_destino,
    cargar_programa_productor,
    cargar_programa_tasa,
    cargar_productor_subtipo
)

from ui.estilos import aplicar_estilos

from ui.home import render_home
from ui.perfil import render_perfil
from ui.destino import render_destino
from ui.programas import render_programas
from ui.resumen import render_resumen


# ==================================================
# CONFIGURACIÓN
# ==================================================

st.set_page_config(
    page_title="Ruta FINAGRO",
    page_icon="🌱",
    layout="wide"
)

aplicar_estilos()

# ==================================================
# CARGA DE CATÁLOGOS
# ==================================================

df_agd = cargar_actividad_grupo_destino()

df_productor = cargar_productor_subtipo()

df_prog_dest = cargar_programa_destino()

df_prog_prod = cargar_programa_productor()

df_prog_tasa = cargar_programa_tasa()

# ==================================================
# SESSION STATE
# ==================================================

S = st.session_state

S.setdefault("pantalla", "home")

S.setdefault("tipo_productor", None)

S.setdefault("perfil", None)

S.setdefault("actividad", None)

S.setdefault("linea_credito", None)

S.setdefault("grupo", None)

S.setdefault("destino", None)

S.setdefault("programas", pd.DataFrame())

# ==================================================
# NAVEGACIÓN
# ==================================================

if S.pantalla == "home":

    render_home(
        df_agd,
        df_productor,
        df_prog_dest,
        df_prog_prod,
        df_prog_tasa
    )

elif S.pantalla == "perfil":

    render_perfil(
        df_productor
    )

elif S.pantalla == "destino":

    render_destino(
        df_agd
    )

elif S.pantalla == "programas":

    render_programas(
        df_prog_dest,
        df_prog_prod,
        df_prog_tasa
    )

elif S.pantalla == "resumen":

    render_resumen()

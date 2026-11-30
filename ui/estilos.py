import streamlit as st

from config import VERDE


def aplicar_estilos():

    st.markdown(
        f"""
        <style>

        .main-title {{
            color:{VERDE};
            font-size:2.5rem;
            font-weight:700;
        }}

        .sub-title {{
            color:#444444;
            font-size:1.1rem;
        }}

        div.stButton > button {{
            width:100%;
            height:70px;
            font-size:18px;
            font-weight:bold;
            border-radius:12px;
        }}

        .card-verde {{
            background:#F4F9EC;
            border-left:8px solid {VERDE};
            padding:20px;
            border-radius:10px;
            margin-bottom:15px;
        }}

        .card-azul {{
            background:#EEF6FF;
            border-left:8px solid #0A84FF;
            padding:20px;
            border-radius:10px;
            margin-bottom:15px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

import streamlit as st

from config import VERDE


def aplicar_estilos():

    st.markdown(
        f"""
        <style>

        .block-container {{
            padding-top:1rem;
        }}

        .main-title {{
            color:{VERDE};
            font-size:2.2rem;
            font-weight:700;
        }}

        .sub-title {{
            color:#555;
            font-size:1rem;
        }}

        div.stButton > button {{
            background:{VERDE};
            color:white;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

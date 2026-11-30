import streamlit as st


def aplicar_estilos():

    st.markdown("""
    <style>

    .stApp {
        background: #ffffff !important;
        font-family: "Segoe UI", "Helvetica Neue", sans-serif;
        padding-top: 20px;
    }

    body {
        background-color: rgb(171,190,76) !important;
    }

    .main-title {
        color: rgb(120,154,61);
        font-size: 2.8rem;
        font-weight: 700;
        line-height: 1.25;
        margin-top: 15px;
        margin-bottom: 0px;
    }

    .sub-title {
        color: #4a4a4a;
        font-size: 1.1rem;
        margin-top: -5px;
        margin-bottom: 25px;
    }

    div.stButton > button {
        background-color: rgb(120,154,61);
        color: white;
        font-size: 20px;
        font-weight: 700;
        height: 60px;
        border-radius: 10px;
        border: none;
    }

    div.stButton > button:hover {
        background-color: rgb(100,134,41);
        color: white;
    }

    .card-home {
        background-color: #f8fbf3;
        border: 2px solid rgb(120,154,61);
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
        min-height: 180px;
    }

    </style>
    """, unsafe_allow_html=True)

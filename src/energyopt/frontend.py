import streamlit as st
import streamlit_authenticator as stauth
from streamlit_option_menu import option_menu
import sys
import os
import yaml
from yaml.loader import SafeLoader

# Ajouter le répertoire src au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Importer les fonctions des pages
from energyopt.pages.home import home_page
from energyopt.pages.decision import decision_page
from energyopt.pages.data import data_page
from energyopt.pages.math import math_page
from energyopt.pages.analysis import analysis_page
from energyopt.pages.configuration import configuration_page

# Configuration d'authentification
with open('config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(
    config['credentials'],
    config['cookie']['name'],
    config['cookie']['key'],
    config['cookie']['expiry_days'],
    config['preauthorized']
)

# Configuration de la page principale
st.set_page_config(
    page_title="EnergyOpt",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar pour paramètres
st.sidebar.title("⚙️ Paramètres")
theme = st.sidebar.selectbox("Thème", ["Clair", "Sombre"], index=0)
st.sidebar.markdown("---")
st.sidebar.markdown("**Navigation**")
st.sidebar.markdown("Utilisez le menu horizontal ci-dessus pour naviguer entre les pages.")

# Appliquer le thème (simple CSS pour sombre)
if theme == "Sombre":
    st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    </style>
    """, unsafe_allow_html=True)

# Menu de navigation horizontal
selected = option_menu(
    menu_title=None,
    options=["🏠 Accueil", "🎯 Décisions", "📊 Données", "🔬 Mathématiques", "📊 Analyses", "⚙️ Configuration"],
    icons=["house", "target", "bar-chart", "flask", "bar-chart", "gear"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#f8f9fa"},
        "icon": {"color": "orange", "font-size": "25px"},
        "nav-link": {
            "font-size": "16px",
            "text-align": "center",
            "margin": "0px",
            "--hover-color": "#eee",
        },
        "nav-link-selected": {"background-color": "#1f77b4"},
    }
)

# Navigation entre les pages
if selected == "🏠 Accueil":
    home_page()

elif selected == "🎯 Décisions":
    decision_page()

elif selected == "📊 Données":
    data_page()

elif selected == "🔬 Mathématiques":
    math_page()

elif selected == "📊 Analyses":
    analysis_page()

elif selected == "⚙️ Configuration":
    configuration_page()

# Footer commun
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <small>⚡ <strong>EnergyOpt MVP</strong> - Plateforme de décision énergétique intelligente</small>
</div>
""", unsafe_allow_html=True)

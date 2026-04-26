import streamlit as st
import base64
from energyopt.data import load_example_series
from energyopt.model import calculate_model_accuracy

def get_base64_of_bin_file(bin_file):
    """Convert image file to base64 string for embedding"""
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_png_as_page_bg(png_file):
    """Set background image for the page"""
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = '''
    <style>
    .stApp {
        background-image: url("data:image/png;base64,%s");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    ''' % bin_str
    st.markdown(page_bg_img, unsafe_allow_html=True)

def home_page():
    """Page d'accueil d'EnergyOpt"""

    # Configuration de la page
    st.set_page_config(
        page_title="EnergyOpt - Accueil",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Style CSS personnalisé
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .subtitle {
        font-size: 1.5rem;
        color: #666;
        text-align: center;
        margin-bottom: 3rem;
    }
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
    }
    .feature-title {
        font-size: 1.3rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .feature-desc {
        font-size: 1rem;
        line-height: 1.6;
    }
    .stats-container {
        display: flex;
        justify-content: space-around;
        margin: 2rem 0;
    }
    .stat-box {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #ffd700;
    }
    .stat-label {
        font-size: 0.9rem;
        color: #e0e0e0;
    }
    </style>
    """, unsafe_allow_html=True)

    # Header principal
    st.markdown('<h1 class="main-header">⚡ EnergyOpt</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Plateforme de pricing et décision intelligente pour le marché de l\'énergie</p>', unsafe_allow_html=True)

    # Section hero avec statistiques
    # Calculer la précision du modèle en temps réel
    sample_data = load_example_series()
    model_accuracy = calculate_model_accuracy(sample_data)
    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">24/7</div>
            <div class="stat-label">Décisions temps réel</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">100+</div>
            <div class="stat-label">Scénarios simulés</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{model_accuracy:.1%}</div>
            <div class="stat-label">Précision modèle</div>
        </div>
        """, unsafe_allow_html=True)

    # Fonctionnalités principales
    st.markdown("## 🚀 Fonctionnalités Clés")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">📊 Analyse Temps Réel</div>
            <div class="feature-desc">
                Traitement des données ENTSO-E en temps réel avec calculs de volatilité,
                corrélation et moments statistiques avancés.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">🎯 Décisions Optimales</div>
            <div class="feature-desc">
                Recommandations intelligentes pour stocker ou vendre l'électricité
                en fonction des prix futurs simulés.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">🔬 Modèles Avancés</div>
            <div class="feature-desc">
                Processus stochastiques avec diffusion et sauts, adaptés aux
                spécificités du marché de l'énergie.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">📈 Simulation Monte Carlo</div>
            <div class="feature-desc">
                Génération de milliers de scénarios pour évaluer les risques
                et optimiser les stratégies de trading.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Section cas d'usage
    st.markdown("## 🎯 Cas d'Usage")

    tab1, tab2, tab3 = st.tabs(["🏭 Traders Énergie", "🔋 Opérateurs Batteries", "🏢 Fournisseurs"])

    with tab1:
        st.markdown("""
        **Optimisation du portefeuille énergétique**
        - Décisions d'achat/vente en temps réel
        - Gestion du risque de volatilité
        - Arbitrage entre marchés européens
        """)

    with tab2:
        st.markdown("""
        **Gestion intelligente des batteries**
        - Charge/décharge optimale
        - Anticipation des pics de prix
        - Maximisation des revenus
        """)

    with tab3:
        st.markdown("""
        **Tarification dynamique**
        - Prix compétitifs en temps réel
        - Réduction des pertes commerciales
        - Adaptation à la demande
        """)

    # Call to action avec navigation
    st.markdown("---")
    st.markdown("## 🎮 Explorez la Plateforme")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        ### 🎯 Outil de Décision
        
        Prenez des décisions optimales en temps réel basées sur les données ENTSO-E.
        """)
        if st.button("Accéder aux Décisions", key="btn_decisions", use_container_width=True):
            st.session_state.page = "decisions"
            st.rerun()

    with col2:
        st.markdown("""
        ### 📊 Données et Métriques
        
        Explorez les données récupérées et les statistiques calculées en temps réel.
        """)
        if st.button("Voir les Données", key="btn_data", use_container_width=True):
            st.session_state.page = "data"
            st.rerun()

    with col3:
        st.markdown("""
        ### 🔬 Mathématiques
        
        Comprenez les modèles et concepts mathématiques derrière EnergyOpt.
        """)
        if st.button("Comprendre les Modèles", key="btn_math", use_container_width=True):
            st.session_state.page = "math"
            st.rerun()

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>⚡ <strong>EnergyOpt</strong> - Révolutionnez votre approche du marché de l'énergie</p>
        <p>Basé sur les données ENTSO-E • Modèles mathématiques avancés • Décisions temps réel</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    home_page()

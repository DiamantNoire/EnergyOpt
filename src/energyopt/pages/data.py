import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

from energyopt.data import build_feature_matrix, fetch_entso_e_with_fallback
from energyopt.model import estimate_moments, describe_volatility


@st.cache_data(ttl=3600)
def get_cached_data(country_code: str, days_back: int):
    """Récupère et cache les données pour 1 heure"""
    return fetch_entso_e_with_fallback(country_code=country_code, days_back=days_back)


def data_page():
    """Page d'accès aux données et métriques"""

    st.title("📊 Données et Métriques ENTSO-E")
    st.markdown("Visualisez les données récupérées via l'API ENTSO-E et les métriques calculées")

    # Configuration de l'API
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        country_code = st.selectbox(
            "Sélectionnez le pays",
            ["FR", "DE", "BE", "NL", "AT", "CH", "IT", "ES"],
            index=0,
            help="Données de prix du marché day-ahead ENTSO-E"
        )
    
    with col2:
        days_back = st.slider("Jours d'historique", 1, 30, 7)
    
    with col3:
        if st.button("🔄 Rafraîchir"):
            st.cache_data.clear()
            st.rerun()
    
    # Récupérer les données
    with st.spinner("Récupération des données ENTSO-E..."):
        series = get_cached_data(country_code, days_back)
        features = build_feature_matrix(series['price'])
    
    st.info(f"✅ {len(series)} heures de données ENTSO-E chargées ({country_code})")

    # Onglets
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Série de Prix", "📐 Statistiques", "📊 Volatilité", "🔍 Détails"])

    with tab1:
        st.subheader("Évolution des prix ENTSO-E")

        # Sélection de l'intervalle
        max_hours = min(len(series), 730)
        hours_back = st.slider("Nombre d'heures à afficher", 24, max_hours, min(48, len(series)))

        recent_data = series.iloc[-hours_back:]

        # Graphique principal
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=recent_data.index,
            y=recent_data['price'],
            mode='lines',
            name='Prix',
            line=dict(color='#1f77b4', width=2),
            fill='tozeroy',
            fillcolor='rgba(31, 119, 180, 0.2)'
        ))

        # Ajouter les statistiques
        mean_price = recent_data['price'].mean()
        std_price = recent_data['price'].std()

        fig.add_hline(
            y=mean_price,
            line_dash="dash",
            line_color="green",
            annotation_text=f"Moyenne: {mean_price:.1f} €/MWh",
            annotation_position="right"
        )

        fig.update_layout(
            title=f"Prix ENTSO-E ({country_code}) - Dernières {hours_back} heures",
            xaxis_title="Heure",
            yaxis_title="Prix (€/MWh)",
            height=500,
            hovermode='x unified'
        )

        st.plotly_chart(fig, use_container_width=True)

        # Statistiques rapides
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Dernier prix", f"{recent_data['price'].iloc[-1]:.2f} €/MWh")
        with col2:
            st.metric("Moyenne", f"{mean_price:.2f} €/MWh")
        with col3:
            st.metric("Min", f"{recent_data['price'].min():.2f} €/MWh")
        with col4:
            st.metric("Max", f"{recent_data['price'].max():.2f} €/MWh")

    with tab2:
        st.subheader("Statistiques Descriptives")

        moments = estimate_moments(series['price'])

        # Affichage des moments
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Moments Centraux")
            st.markdown(f"""
            - **Moyenne (μ)** : {moments['mean']:.4f}
            - **Écart-type (σ)** : {moments['std']:.4f}
            - **Variance (σ²)** : {moments['std']**2:.4f}
            """)

        with col2:
            st.markdown("### Moments Supérieurs")
            st.markdown(f"""
            - **Asymétrie (Skewness)** : {moments['skewness']:.4f}
            - **Aplatissement (Kurtosis)** : {moments['kurtosis']:.4f}
            - **Excès de Kurtosis** : {moments['kurtosis'] - 3:.4f}
            """)

        # Distribution des rendements
        st.markdown("### Distribution des Rendements")

        returns = series['price'].pct_change().dropna()

        fig = go.Figure()

        fig.add_trace(go.Histogram(
            x=returns,
            nbinsx=50,
            name='Rendements',
            marker_color='#1f77b4'
        ))

        fig.update_layout(
            title="Distribution des rendements logarithmiques",
            xaxis_title="Rendement",
            yaxis_title="Fréquence",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.subheader("Analyse de Volatilité")

        # Volatilité mobile
        vol_24h = describe_volatility(series['price'], window=24)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=vol_24h.index,
            y=vol_24h,
            mode='lines',
            name='Volatilité 24h',
            line=dict(color='#ff7f0e', width=2)
        ))

        fig.update_layout(
            title="Volatilité Mobile (24 heures)",
            xaxis_title="Heure",
            yaxis_title="Volatilité Annualisée",
            height=400,
            hovermode='x'
        )

        st.plotly_chart(fig, use_container_width=True)

        # Statistiques de volatilité
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Vol moyenne", f"{vol_24h.mean():.4f}")
        with col2:
            st.metric("Vol min", f"{vol_24h.min():.4f}")
        with col3:
            st.metric("Vol max", f"{vol_24h.max():.4f}")

    with tab4:
        st.subheader("Tableau Détaillé des Données")

        # Pagination
        rows_per_page = st.selectbox("Lignes par page", [50, 100, 200, 500], index=1)
        total_rows = len(series)
        max_pages = (total_rows // rows_per_page) + 1
        page = st.slider("Page", 1, max_pages, 1)
        start_idx = (page - 1) * rows_per_page
        end_idx = min(start_idx + rows_per_page, total_rows)

        # Calcul des métriques alignées
        returns_pct = series['price'].pct_change() * 100
        vol_24h_full = describe_volatility(series['price'], window=24)
        
        # Créer le DataFrame avec des indices alignés
        display_df = pd.DataFrame({
            'Heure': series.index,
            'Prix (€/MWh)': series['price'].values,
            'Rendement (%)': returns_pct.values,
            'Volatilité 24h': vol_24h_full.reindex(series.index, method='ffill').values
        }).iloc[start_idx:end_idx]

        st.dataframe(
            display_df,
            use_container_width=True,
            height=500
        )

        st.markdown(f"Affichage de {start_idx+1} à {end_idx} sur {total_rows} lignes (Page {page}/{max_pages})")

        # Télécharger les données
        csv = display_df.to_csv(index=False)
        st.download_button(
            label="📥 Télécharger les données (CSV)",
            data=csv,
            file_name=f"energyopt_data_{country_code}_page{page}.csv",
            mime="text/csv"
        )

    # Section API
    with st.expander("🔗 Configuration API ENTSO-E", expanded=False):
        st.markdown("""
        ### Connecter vos propres données ENTSO-E

        **Étape 1 : Obtenir un token ENTSO-E**
        1. Aller sur https://www.entsoe.eu/
        2. S'inscrire et demander un token
        3. Copier le token reçu par email

        **Étape 2 : Configurer le token**
        
        Option A - Variable d'environnement (recommandé) :
        ```bash
        export ENTSO_E_TOKEN="votre_token_ici"
        ```

        Option B - Fichier `.env` :
        ```
        ENTSO_E_TOKEN=votre_token_ici
        ```

        **Codes pays supportés :**
        - FR : France (RTE)
        - DE : Allemagne
        - BE : Belgique
        - NL : Pays-Bas
        - AT : Autriche
        - CH : Suisse
        - IT : Italie
        - ES : Espagne

        **Données disponibles :**
        - Prix day-ahead (€/MWh)
        - Production par source
        - Consommation prévue
        - Flux inter-frontaliers

        **Note :** Si pas de token, les données sont simulées mais réalistes.
        """)


import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from energyopt.data import load_example_series
from energyopt.decision import battery_signal
from energyopt.model import generate_price_scenarios, estimate_moments


def decision_page():
    """Page de logique de décision EnergyOpt"""

    st.set_page_config(
        page_title="EnergyOpt - Décisions",
        page_icon="🎯",
        layout="wide"
    )

    # Navigation
    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("🏠 Accueil", use_container_width=True):
            st.rerun()

    with col2:
        st.title("🎯 Outil de Décision - EnergyOpt")

    st.markdown("Interface interactive pour prendre des décisions optimales sur le marché de l'énergie")

    # Sidebar pour les paramètres
    st.sidebar.header("⚙️ Paramètres de décision")

    current_price = st.sidebar.number_input(
        "Prix actuel (€/MWh)",
        min_value=0.0,
        value=50.0,
        step=1.0,
        help="Prix spot actuel sur le marché"
    )

    cost_charge = st.sidebar.number_input(
        "Coût de charge (€/MWh)",
        min_value=0.0,
        value=10.0,
        step=1.0,
        help="Coût pour charger la batterie ou produire"
    )

    horizon = st.sidebar.slider(
        "Horizon de prévision (heures)",
        min_value=1,
        max_value=24,
        value=6,
        help="Période sur laquelle simuler les prix futurs"
    )

    risk_premium = st.sidebar.slider(
        "Prime de risque (€)",
        min_value=0.0,
        max_value=20.0,
        value=5.0,
        step=0.5,
        help="Marge de sécurité pour la décision"
    )

    # Charger les données d'exemple
    series = load_example_series()
    recent_series = series.iloc[-48:]  # Dernières 48 heures

    # Générer les scénarios
    scenarios = generate_price_scenarios(recent_series, horizon=horizon, n_paths=100)

    # Calculer la décision
    decision_result = battery_signal(recent_series, cost_charge=cost_charge, horizon=horizon, risk_premium=risk_premium)

    # Layout principal
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📊 Évolution des prix récente")

        # Graphique des prix
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=recent_series.index,
            y=recent_series['price'],
            mode='lines',
            name='Prix (€/MWh)',
            line=dict(color='blue', width=2)
        ))

        # Ajouter le prix actuel
        fig.add_trace(go.Scatter(
            x=[recent_series.index[-1]],
            y=[current_price],
            mode='markers',
            name='Prix actuel',
            marker=dict(color='red', size=10, symbol='star')
        ))

        fig.update_layout(
            title="Prix ENTSO-E simulés (dernières 48h)",
            xaxis_title="Heure",
            yaxis_title="Prix (€/MWh)",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("🎯 Recommandation")

        # Afficher la décision
        if decision_result['decision'] == 'vendre':
            st.error("🔴 **VENDRE MAINTENANT**")
            st.markdown("**Raison :** Le prix actuel est supérieur à la valeur future attendue")
        else:
            st.success("🟢 **STOCKER / ATTENDRE**")
            st.markdown("**Raison :** Un pic de prix est attendu dans les prochaines heures")

        # Métriques principales
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Prix actuel", f"{decision_result['current_price']:.1f} €/MWh")
        with col_b:
            st.metric("Seuil décision", f"{decision_result['decision_threshold']:.1f} €/MWh")

        st.metric("Valeur future attendue", f"{decision_result['expected_future_value']:.1f} €/MWh")

        # Métriques statistiques
        moments = estimate_moments(recent_series)
        st.subheader("📈 Statistiques du marché")
        col_c, col_d = st.columns(2)
        with col_c:
            st.metric("Volatilité", f"{moments['std']:.3f}")
            st.metric("Asymétrie", f"{moments['skewness']:.3f}")
        with col_d:
            st.metric("Kurtosis", f"{moments['kurtosis']:.1f}")
            st.metric("Moyenne", f"{moments['mean']:.2f}")

    # Section scénarios
    st.subheader("🔮 Scénarios de prix futurs")

    # Graphique des scénarios
    fig_scenarios = go.Figure()

    # Quelques scénarios représentatifs
    for i in [0, 25, 50, 75, 99]:
        scenario_prices = scenarios[i, :]
        fig_scenarios.add_trace(go.Scatter(
            x=list(range(len(scenario_prices))),
            y=scenario_prices,
            mode='lines',
            name=f'Scénario {i+1}',
            line=dict(width=1, color='lightgray'),
            showlegend=False
        ))

    # Prix moyen
    mean_prices = scenarios.mean(axis=0)
    fig_scenarios.add_trace(go.Scatter(
        x=list(range(len(mean_prices))),
        y=mean_prices,
        mode='lines',
        name='Prix moyen',
        line=dict(color='red', width=3)
    ))

    # Ajouter le seuil de décision
    threshold_line = [decision_result['decision_threshold']] * len(mean_prices)
    fig_scenarios.add_trace(go.Scatter(
        x=list(range(len(mean_prices))),
        y=threshold_line,
        mode='lines',
        name='Seuil décision',
        line=dict(color='orange', width=2, dash='dash')
    ))

    fig_scenarios.update_layout(
        title=f"Projection des prix sur {horizon} heures (100 scénarios Monte Carlo)",
        xaxis_title="Heures futures",
        yaxis_title="Prix (€/MWh)",
        height=400
    )

    st.plotly_chart(fig_scenarios, use_container_width=True)

    # Section explication
    with st.expander("💡 Comprendre la logique de décision", expanded=True):
        st.markdown(f"""
        ### Règle de décision actuelle

        **Condition :** Vendre si Prix actuel > Seuil de décision

        **Calcul du seuil :**
        - Valeur future attendue : {decision_result['expected_future_value']:.1f} €/MWh
        - Moins prime de risque : {risk_premium} €/MWh
        - **Seuil = {decision_result['decision_threshold']:.1f} €/MWh**

        ### Modèle utilisé

        **Processus stochastique :**
        - Diffusion géométrique brownienne avec sauts
        - Paramètres calibrés sur les données historiques
        - λ (fréquence sauts) = 0.2, μ (moyenne sauts) = 0.02, σ (vol saut) = 0.08

        **Simulation Monte Carlo :**
        - {scenarios.shape[0]} trajectoires générées
        - Horizon de {horizon} heures
        - Prise en compte de la volatilité et des queues épaisses

        **Métriques statistiques :**
        - Volatilité : {moments['std']:.3f} (écart-type des rendements)
        - Asymétrie : {moments['skewness']:.3f} (mesure de l'asymétrie)
        - Kurtosis : {moments['kurtosis']:.1f} (mesure des queues épaisses)
        """)

    # Section API
    with st.expander("🔗 API REST", expanded=False):
        st.markdown("""
        ### Endpoint de recommandation

        ```bash
        curl "http://127.0.0.1:8000/recommendation?current_price=50&cost_charge=10&horizon=6"
        ```

        **Paramètres :**
        - `current_price` : Prix spot actuel (€/MWh)
        - `cost_charge` : Coût de charge (€/MWh)
        - `horizon` : Horizon de prévision (heures)
        - `risk_premium` : Prime de risque (€)

        **Réponse :**
        ```json
        {
          "current_price": 50.0,
          "expected_future_value": 45.2,
          "risk_premium": 5.0,
          "decision": "stocker",
          "decision_threshold": 40.2
        }
        ```
        """)

if __name__ == "__main__":
    decision_page()

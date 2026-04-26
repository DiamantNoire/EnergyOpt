import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

from energyopt.data import load_example_series
from energyopt.decision import decision_rule
from energyopt.model import generate_price_scenarios, fit_arima


def run_backtest(
    series: pd.Series,
    horizon: int,
    cost_charge: float,
    risk_premium: float,
    n_paths: int = 100,
    max_points: int = 50,
):
    history_size = len(series) - horizon
    start_idx = max(24, history_size - max_points)
    results = []

    for idx in range(start_idx, history_size):
        history = series.iloc[:idx]
        if len(history) < 24:
            continue

        current_price = history.iloc[-1]
        scenarios = generate_price_scenarios(history, horizon=horizon, n_paths=n_paths)
        decision = decision_rule(current_price, scenarios, cost_charge=cost_charge, risk_premium=risk_premium)

        future_prices = series.iloc[idx: idx + horizon]
        future_mean = float(future_prices.mean())

        actual_decision = "vendre" if current_price >= (future_mean - cost_charge) else "stocker"
        profit = (
            current_price - future_mean
            if decision["decision"] == "vendre"
            else future_mean - current_price - cost_charge
        )

        results.append(
            {
                "Heure": history.index[-1],
                "Prix actuel": float(current_price),
                "Décision": decision["decision"],
                "Seuil": decision["decision_threshold"],
                "Décision réelle": actual_decision,
                "Profit simulé": round(profit, 2),
                "Moyenne future": round(future_mean, 2),
            }
        )

    return pd.DataFrame(results)


def analysis_page():
    st.title("📊 Analyses Avancées")
    st.markdown(
        "Analyse backtest, qualité de prévision et métriques de risque pour mieux piloter la stratégie EnergyOpt."
    )

    # Paramètres d'analyse
    col1, col2, col3 = st.columns(3)
    with col1:
        horizon = st.number_input("Horizon d'analyse (heures)", min_value=1, max_value=24, value=6)
    with col2:
        cost_charge = st.number_input("Coût de charge (€/MWh)", min_value=0.0, value=10.0, step=0.5)
    with col3:
        risk_premium = st.number_input("Prime de risque (€)", min_value=0.0, value=5.0, step=0.5)

    series = load_example_series()
    st.info("Données de démonstration utilisées pour l'analyse. Remplacez par ENTSO-E pour l'environnement de production.")

    # Backtest de décision
    with st.spinner("Exécution du backtest..."):
        results = run_backtest(
            series["price"],
            horizon=horizon,
            cost_charge=cost_charge,
            risk_premium=risk_premium,
            n_paths=100,
            max_points=50,
        )

    if results.empty:
        st.warning("Pas assez de données pour réaliser le backtest.")
        return

    accuracy = (results["Décision"] == results["Décision réelle"]).mean()
    total_profit = results["Profit simulé"].sum()
    avg_profit = results["Profit simulé"].mean()
    sell_rate = (results["Décision"] == "vendre").mean()

    st.markdown("### Résultats du backtest")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Taux de bonnes décisions", f"{accuracy:.1%}")
    with col2:
        st.metric("Profit total simulé", f"{total_profit:.2f} €/MWh")
    with col3:
        st.metric("Profit moyen", f"{avg_profit:.2f} €/MWh")
    with col4:
        st.metric("Part de ventes", f"{sell_rate:.1%}")

    # Visualisation des décisions
    st.subheader("Décisions vs réalité")
    decision_counts = results["Décision"].value_counts().reindex(["stocker", "vendre"]).fillna(0)
    fig = go.Figure()
    fig.add_trace(go.Bar(x=decision_counts.index, y=decision_counts.values, marker_color=["#1f77b4", "#ff7f0e"]))
    fig.update_layout(title="Répartition des décisions dans le backtest", yaxis_title="Nombre de périodes")
    st.plotly_chart(fig, use_container_width=True)

    # Courbe de performance
    st.subheader("Performance simulée dans le temps")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=results["Heure"],
        y=results["Profit simulé"].cumsum(),
        mode="lines+markers",
        name="Profit cumulé",
        line=dict(color="#2ca02c", width=3),
    ))
    fig2.update_layout(title="Profit cumulé simulé", xaxis_title="Date/Heure", yaxis_title="Profit cumulé (€/MWh)")
    st.plotly_chart(fig2, use_container_width=True)

    # Tableau détaillé
    st.subheader("Détail des dernières décisions")
    st.dataframe(results.tail(20), use_container_width=True)

    # Diagnostics ARIMA
    st.subheader("Diagnostic de prévision ARIMA")
    arima_series = series["price"]
    if len(arima_series) > horizon + 24:
        train = arima_series.iloc[:-horizon]
        actual = arima_series.iloc[-horizon:]
        forecast = fit_arima(train, order=(1, 0, 1)).forecast(steps=horizon)
        mape = np.mean(np.abs((actual - forecast) / actual)) * 100

        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=actual.index, y=actual, mode="lines+markers", name="Réel", line=dict(color="#1f77b4")))
        fig3.add_trace(go.Scatter(x=actual.index, y=forecast, mode="lines+markers", name="ARIMA prévision", line=dict(color="#ff7f0e", dash="dash")))
        fig3.update_layout(title="ARIMA : prévision vs réel", xaxis_title="Heure", yaxis_title="Prix (€/MWh)")
        st.plotly_chart(fig3, use_container_width=True)

        st.markdown(f"**MAPE ARIMA** : {mape:.2f}%")
    else:
        st.info("Pas assez de données pour le diagnostic ARIMA.")

    with st.expander("📌 Interprétation métier", expanded=True):
        st.markdown(
            """
            - Le backtest compare les décisions simulées à une vérité terrain simple basée sur la moyenne des prix futurs.
            - Une bonne décision est une action qui maximise le profit entre vente immédiate et stockage.
            - Les seuils et la prime de risque ont un impact direct sur l'agressivité des décisions.
            - `Taux de bonnes décisions` et `Profit simulé` doivent être interprétés ensemble :
                - un taux élevé sans profit n'est pas suffisant
                - un profit moyen négatif indique un calibrage trop agressif
            """
        )


if __name__ == "__main__":
    analysis_page()

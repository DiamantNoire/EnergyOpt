import pandas as pd

from energyopt.data import load_example_series
from energyopt.decision import battery_signal


def run_example() -> None:
    series = load_example_series()
    serie_recent = series.iloc[-48:]
    result = battery_signal(serie_recent, cost_charge=10.0, horizon=6, risk_premium=5.0)
    print("Cas d'usage batterie")
    print(f"Dernier prix observé: {result['current_price']} €/MWh")
    print(f"Valeur future attendue: {result['expected_future_value']} €/MWh")
    print(f"Seuil de décision: {result['decision_threshold']} €/MWh")
    print(f"Recommandation: {result['decision']}")


if __name__ == "__main__":
    run_example()

import numpy as np
import pandas as pd


def expected_future_value(scenarios: np.ndarray, cost_charge: float = 0.0, horizon: int = 6) -> float:
    terminal_prices = scenarios[:, -1]
    net_prices = terminal_prices - cost_charge
    return float(np.mean(np.maximum(net_prices, 0.0)))


def decision_rule(
    current_price: float,
    scenarios: np.ndarray,
    cost_charge: float = 10.0,
    risk_premium: float = 5.0,
) -> dict[str, float | str]:
    ev_future = expected_future_value(scenarios, cost_charge=cost_charge)
    threshold = ev_future - risk_premium
    decision = "stocker" if current_price < threshold else "vendre"
    return {
        "current_price": current_price,
        "expected_future_value": round(ev_future, 2),
        "risk_premium": risk_premium,
        "decision": decision,
        "decision_threshold": round(threshold, 2),
    }


def battery_signal(
    price_series: pd.Series,
    cost_charge: float = 10.0,
    horizon: int = 6,
    risk_premium: float = 5.0,
) -> dict[str, float | str]:
    from .model import generate_price_scenarios

    current_price = price_series.iloc[-1].item()
    scenarios = generate_price_scenarios(price_series, horizon=horizon, n_paths=500)
    return decision_rule(current_price, scenarios, cost_charge=cost_charge, risk_premium=risk_premium)

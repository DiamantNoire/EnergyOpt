import pytest
import numpy as np
import pandas as pd

from energyopt.data import load_example_series
from energyopt.decision import battery_signal, expected_future_value, decision_rule


def test_battery_signal_returns_decision() -> None:
    series = load_example_series()
    result = battery_signal(series.iloc[-24:], cost_charge=10.0, horizon=6, risk_premium=5.0)
    assert result["decision"] in {"stocker", "vendre"}
    assert result["expected_future_value"] >= 0.0
    assert result["decision_threshold"] >= 0.0


class TestDecisionExtended:
    """Tests étendus pour les fonctions de décision"""

    @pytest.fixture
    def sample_scenarios(self):
        """Scénarios de prix d'exemple"""
        np.random.seed(42)
        return np.random.uniform(40, 60, (100, 7))  # 100 scénarios, 7 points

    def test_expected_future_value(self, sample_scenarios):
        """Test de expected_future_value"""
        ev = expected_future_value(sample_scenarios, cost_charge=10.0)
        assert isinstance(ev, float)
        assert ev >= 0

    def test_decision_rule(self, sample_scenarios):
        """Test de decision_rule"""
        result = decision_rule(45.0, sample_scenarios, cost_charge=10.0, risk_premium=5.0)
        assert 'decision' in result
        assert result['decision'] in ['stocker', 'vendre']
        assert 'expected_future_value' in result
        assert 'decision_threshold' in result

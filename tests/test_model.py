import pytest
import numpy as np
import pandas as pd
from energyopt.model import (
    describe_volatility,
    estimate_moments,
    calculate_model_accuracy,
    simulate_jump_diffusion,
    generate_price_scenarios
)


class TestModel:
    """Tests pour les fonctions du modèle"""

    @pytest.fixture
    def sample_price_series(self):
        """Série de prix d'exemple pour les tests"""
        np.random.seed(42)
        dates = pd.date_range('2023-01-01', periods=100, freq='H')
        prices = 50 + np.cumsum(np.random.normal(0, 0.01, 100))
        return pd.Series(prices, index=dates)

    def test_describe_volatility(self, sample_price_series):
        """Test de la fonction describe_volatility"""
        vol = describe_volatility(sample_price_series, window=24)
        assert len(vol) == len(sample_price_series)
        assert vol.notna().all()
        assert (vol >= 0).all()

    def test_estimate_moments(self, sample_price_series):
        """Test de la fonction estimate_moments"""
        moments = estimate_moments(sample_price_series)
        assert 'mean' in moments
        assert 'std' in moments
        assert 'skewness' in moments
        assert 'kurtosis' in moments
        assert moments['std'] >= 0
        assert isinstance(moments['mean'], float)

    def test_calculate_model_accuracy(self, sample_price_series):
        """Test de la fonction calculate_model_accuracy"""
        accuracy = calculate_model_accuracy(sample_price_series, test_size=10)
        assert 0 <= accuracy <= 1
        assert isinstance(accuracy, float)

    def test_simulate_jump_diffusion(self):
        """Test de la fonction simulate_jump_diffusion"""
        prices = simulate_jump_diffusion(
            current_price=50.0,
            mu=0.01,
            sigma=0.1,
            jump_lambda=0.1,
            jump_mu=0.02,
            jump_sigma=0.05,
            steps=10,
            n_paths=100
        )
        assert prices.shape == (100, 11)  # n_paths, steps+1
        assert (prices >= 0).all()  # Prix positifs

    def test_generate_price_scenarios(self, sample_price_series):
        """Test de la fonction generate_price_scenarios"""
        scenarios = generate_price_scenarios(sample_price_series, horizon=6, n_paths=50)
        assert scenarios.shape[0] == 50  # n_paths
        assert scenarios.shape[1] == 7   # horizon + 1
        assert (scenarios >= 0).all()


if __name__ == "__main__":
    pytest.main([__file__])
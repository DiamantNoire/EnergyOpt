from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from .data import load_example_series
from .decision import decision_rule
from .model import generate_price_scenarios

app = FastAPI(title="EnergyOpt Decision Engine")


class RecommendationResponse(BaseModel):
    current_price: float
    expected_future_value: float
    risk_premium: float
    decision: str
    decision_threshold: float


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/recommendation", response_model=RecommendationResponse)
def get_recommendation(
    current_price: float = Query(..., ge=0.0),
    cost_charge: float = Query(10.0, ge=0.0),
    horizon: int = Query(6, ge=1, le=24),
    risk_premium: float = Query(5.0, ge=0.0),
) -> RecommendationResponse:
    series = load_example_series()
    scenarios = generate_price_scenarios(series, horizon=horizon, n_paths=400)
    result = decision_rule(current_price, scenarios, cost_charge=cost_charge, risk_premium=risk_premium)
    return RecommendationResponse(**result)


@app.get("/example")
def get_example() -> dict[str, object]:
    series = load_example_series()
    return {
        "start": str(series.index[0]),
        "end": str(series.index[-1]),
        "mean_price": float(series["price"].mean()),
        "volatility_24h": float(series["price"].pct_change().std() * 24**0.5),
    }

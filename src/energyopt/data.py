import os
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import requests


def fetch_entso_e_prices(
    start: str,
    end: str,
    country_code: str = "FR",
    token: str | None = None
) -> pd.DataFrame | None:
    """
    Récupère les prix ENTSO-E via l'API externe.
    
    Paramètres :
    - start : Date de début (format YYYYMMDDHH)
    - end : Date de fin (format YYYYMMDDHH)
    - country_code : Code du pays (FR, DE, BE, etc.)
    - token : Token ENTSO-E (ou env var ENTSO_E_TOKEN)
    
    Retour : DataFrame ou None si erreur
    """
    token = token or os.getenv("ENTSO_E_TOKEN")
    
    if not token:
        return None
    
    url = "https://api.entsoe.eu/api"
    
    # Mapping des domaines pays
    domain_mapping = {
        "FR": "10YFR-RTE------C",
        "DE": "10Y1001A1001A82H",
        "BE": "10YBE----------2",
        "NL": "10YNL----------L",
        "AT": "10YAT-APG------L",
        "CH": "10YCH-SWAPAG---L",
        "IT": "10YIT-GRTN-----B",
        "ES": "10YES-REE------0",
    }
    
    in_domain = domain_mapping.get(country_code)
    if not in_domain:
        return None
    
    params = {
        "documentType": "A44",  # Day-ahead prices
        "processType": "A01",   # Day-ahead market
        "in_Domain": in_domain,
        "out_Domain": in_domain,
        "periodStart": start,
        "periodEnd": end,
        "securityToken": token,
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        
        # Parser XML ENTSO-E (simplifié)
        # Format : timePeriod avec resolution=PT60M
        import xml.etree.ElementTree as ET
        root = ET.fromstring(response.content)
        
        prices = []
        times = []
        
        # Namespace ENTSO-E
        ns = {'ns': 'urn:iec62325.351:tc57wg16:451-1:energymarketresults:3:0'}
        
        for ts in root.findall('.//ns:TimeSeries', ns):
            period = ts.find('ns:Period', ns)
            if period is None:
                continue
            
            time_interval = period.find('ns:timeInterval', ns)
            start_time = time_interval.find('ns:start', ns).text if time_interval is not None else None
            
            for point in period.findall('ns:Point', ns):
                price_str = point.find('ns:price.amount', ns)
                if price_str is not None:
                    try:
                        prices.append(float(price_str.text))
                        if len(times) == 0 and start_time:
                            # Générer les heures à partir de start_time
                            dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                            times = [dt + timedelta(hours=i) for i in range(len(prices))]
                    except (ValueError, AttributeError):
                        pass
        
        if prices and times:
            return pd.DataFrame({
                "timestamp": times,
                "price": prices
            }).set_index("timestamp")
        
    except requests.exceptions.RequestException as e:
        print(f"Erreur API ENTSO-E: {e}")
        return None
    except Exception as e:
        print(f"Erreur parsing ENTSO-E: {e}")
        return None
    
    return None


def fetch_entso_e_with_fallback(
    country_code: str = "FR",
    days_back: int = 7
) -> pd.DataFrame:
    """Récupère les données ENTSO-E avec fallback sur données simulées"""
    
    end_time = datetime.now()
    start_time = end_time - timedelta(days=days_back)
    
    start_str = start_time.strftime("%Y%m%d%H00")
    end_str = end_time.strftime("%Y%m%d%H00")
    
    # Essayer de récupérer depuis ENTSO-E
    data = fetch_entso_e_prices(start_str, end_str, country_code)
    
    if data is not None and len(data) > 0:
        return data
    
    # Fallback : données simulées réalistes
    print("⚠️ API ENTSO-E non disponible, utilisation de données simulées")
    return simulate_entsoe_price_series(
        start=start_time.isoformat(),
        periods=24 * days_back,
        base_price=60.0
    )



def clean_price_series(df: pd.DataFrame, timestamp_col: str = "timestamp", price_col: str = "price") -> pd.DataFrame:
    df = df.copy()
    df[timestamp_col] = pd.to_datetime(df[timestamp_col])
    df = df.sort_values(timestamp_col).reset_index(drop=True)
    df = df.loc[df[price_col].notna()]
    df = df.set_index(timestamp_col)
    return df


def build_feature_matrix(price_series: pd.Series) -> pd.DataFrame:
    df = pd.DataFrame({"price": price_series})
    df["return"] = df["price"].pct_change().fillna(0)
    df["delta"] = df["price"].diff().fillna(0)
    df["hour"] = df.index.hour
    df["weekday"] = df.index.weekday
    df["rolling_vol_24h"] = df["return"].rolling(window=24, min_periods=1).std() * np.sqrt(24)
    return df


def simulate_entsoe_price_series(
    start: str = "2026-04-01 00:00",
    periods: int = 168,
    freq: str = "H",
    base_price: float = 60.0,
    seasonality_amplitude: float = 20.0,
    spike_probability: float = 0.08,
    spike_magnitude: float = 80.0,
) -> pd.DataFrame:
    index = pd.date_range(start=start, periods=periods, freq=freq.lower())
    hours = index.hour
    seasonality = seasonality_amplitude * np.sin(2 * np.pi * hours / 24)
    noise = np.random.normal(scale=8.0, size=periods)
    spikes = np.random.binomial(1, spike_probability, size=periods) * np.random.exponential(scale=spike_magnitude, size=periods)
    prices = np.clip(base_price + seasonality + noise + spikes, a_min=0.0, a_max=None)
    return pd.DataFrame({"timestamp": index, "price": prices}).set_index("timestamp")


def load_example_series() -> pd.DataFrame:
    return simulate_entsoe_price_series()

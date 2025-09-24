# ml/dataset.py
import pandas as pd
from data.fetcher import fetch_ohlcv
from data.indicators import add_indicators

def build_dataset(symbol: str, timeframe: str = "1h", limit: int = 1000):
    """Fetch OHLCV, add indicators, and build dataset for ML"""
    df = fetch_ohlcv(symbol, timeframe, limit)
    df = add_indicators(df)

    # Target: next candle return (close-to-close % change)
    df["return"] = df["close"].pct_change().shift(-1)

    # Classification label: 1 = up, 0 = down/flat
    df["target"] = (df["return"] > 0).astype(int)

    # Drop NaNs
    df = df.dropna()

    # Features
    features = ["close", "sma_20", "sma_50", "rsi_14", "macd", "signal"]
    X = df[features]
    y = df["target"]

    return X, y, df

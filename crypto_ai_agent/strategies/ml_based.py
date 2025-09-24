# strategies/ml_based.py
import joblib
import pandas as pd
import os
from data.indicators import add_indicators

def load_model(symbol: str):
    """Load trained model for given symbol"""
    model_path = f"models/{symbol.replace('/', '_')}_rf.pkl"
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found: {model_path}. Run train_main.py first.")
    return joblib.load(model_path)

def generate_ml_signals(df: pd.DataFrame, symbol: str):
    """Generate signals using ML model predictions"""
    model = load_model(symbol)

    # Ensure indicators are present
    df = add_indicators(df)

    features = ["close", "sma_20", "sma_50", "rsi_14", "macd", "signal"]

    # Predict
    df["pred"] = model.predict(df[features])

    # Convert predictions to trading signals
    # 1 = Buy, -1 = Sell, 0 = Hold
    df["ml_signal"] = df["pred"].replace({1: 1, 0: -1})

    return df

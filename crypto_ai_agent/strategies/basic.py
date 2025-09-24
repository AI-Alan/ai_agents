# strategies/basic.py
import pandas as pd

def generate_signals(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate buy/sell signals using RSI + MACD + SMA confirmation strategy.
    """
    # --- Simple Moving Averages ---
    df["sma_fast"] = df["close"].rolling(window=10).mean()
    df["sma_slow"] = df["close"].rolling(window=30).mean()

    # --- RSI (Relative Strength Index) ---
    delta = df["close"].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df["rsi"] = 100 - (100 / (1 + rs))

    # --- MACD ---
    ema12 = df["close"].ewm(span=12, adjust=False).mean()
    ema26 = df["close"].ewm(span=26, adjust=False).mean()
    df["macd"] = ema12 - ema26
    df["macd_signal"] = df["macd"].ewm(span=9, adjust=False).mean()

    # --- Buy / Sell conditions ---
    df["signal"] = 0

    # Buy: fast SMA > slow SMA, RSI < 70, MACD > Signal
    df.loc[
        (df["sma_fast"] > df["sma_slow"]) &
        (df["rsi"] < 70) &
        (df["macd"] > df["macd_signal"]),
        "signal"
    ] = 1

    # Sell: fast SMA < slow SMA, RSI > 30, MACD < Signal
    df.loc[
        (df["sma_fast"] < df["sma_slow"]) &
        (df["rsi"] > 30) &
        (df["macd"] < df["macd_signal"]),
        "signal"
    ] = -1

    return df

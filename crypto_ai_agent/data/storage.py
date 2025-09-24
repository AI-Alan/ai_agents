import sqlite3 
import pandas as pd
from pathlib import Path

DB_PATH = Path("data/market_data.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ohlcv(
                   symbol TEXT,
                   ts INTEGER,
                   open REAL,
                   high REAL,
                   low REAL,
                   close REAL,
                   volume REAL,
                   PRIMARY KEY(symbol , ts)

                   )
                   """)
    
    conn.commit()
    conn.close()


def save_ohlcv(symbol: str, df: pd.DataFrame):
    conn = sqlite3.connect(DB_PATH)
    df_reset = df.reset_index()
    df_reset["ts"] = df_reset["ts"].astype(int) // 10**9  # to seconds
    df_reset["symbol"] = symbol
    df_reset.to_sql("ohlcv", conn, if_exists="append", index=False)
    conn.close()

def load_ohlcv(symbol: str, limit: int = 100) -> pd.DataFrame:
    conn = sqlite3.connect(DB_PATH)
    query = f"""
        SELECT ts, open, high, low, close, volume
        FROM ohlcv
        WHERE symbol = ?
        ORDER BY ts DESC
        LIMIT ?
    """
    df = pd.read_sql(query, conn, params=(symbol, limit))
    conn.close()
    df["ts"] = pd.to_datetime(df["ts"], unit="s", utc=True)
    return df.set_index("ts").sort_index()
    
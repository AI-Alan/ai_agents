import ccxt
import pandas as pd
import yaml


class OHLCVSource:
    def __init__(self, cfg_path="config/config.yaml"):
        cfg = yaml.safe_load(open(cfg_path))
        self.symbols = cfg["universe"]
        self.tf = cfg["timeframe"]
        self.exchange = getattr(ccxt, cfg["exchange"])()

    def fetch(self, symbol: str, limit: int = 200) -> pd.DataFrame:
        """Fetch OHLCV candles for one symbol"""
        ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe=self.tf, limit=limit)
        df = pd.DataFrame(
            ohlcv, columns=["ts", "open", "high", "low", "close", "volume"]
        )
        df["ts"] = pd.to_datetime(df["ts"], unit="ms", utc=True)
        df.set_index("ts", inplace=True)
        return df

    def fetch_all(self, limit: int = 200) -> dict[str, pd.DataFrame]:
        """Fetch OHLCV for all symbols in config"""
        return {sym: self.fetch(sym, limit) for sym in self.symbols}

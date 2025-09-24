import ccxt
import datetime

class DataFetcher:
    def __init__(self, exchange_name="binance"):
        self.exchange = getattr(ccxt, exchange_name)()
    
    def fetch_market_summary(self, symbol="BTC/USDT", timeframe="1h", limit=50):
        """
        Fetch OHLCV data and create a human-readable market summary.
        """
        ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
        ticker = self.exchange.fetch_ticker(symbol)
        
        closes = [c[4] for c in ohlcv]
        avg_price = sum(closes) / len(closes)
        latest_price = closes[-1]
        change_24h = ticker["percentage"]
        volume = ticker["baseVolume"]

        summary = f"""
        Market Summary for {symbol} ({timeframe}):
        Latest Price: ${latest_price:,.2f}
        Avg Price (last {limit} candles): ${avg_price:,.2f}
        24h Change: {change_24h:.2f}%
        Volume (24h): {volume:,.2f}
        Time (UTC): {datetime.datetime.utcnow()}
        """
        return summary

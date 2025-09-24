# trading_bot.py

import time

class TradingBot:
    def __init__(self, pipeline, trader, symbol="BTCUSDT", trade_size=0.001, interval=60):
        """
        pipeline : your trading_pipeline object
        trader   : PaperTrader or BinanceTrader
        """
        self.pipeline = pipeline
        self.trader = trader
        self.symbol = symbol
        self.trade_size = trade_size
        self.interval = interval

    def run(self):
        print(f"[TradingBot] Running with pipeline on {self.symbol} (interval={self.interval}s)")
        while True:
            try:
                # 🔥 Call your workflow here
                decision = self.pipeline.run(self.symbol)   # "BUY", "SELL", "HOLD"
                price = self.trader.get_current_price(self.symbol)

                print(f"[Decision] {decision} @ {price}")

                if decision == "BUY":
                    self.trader.buy_market(self.symbol, self.trade_size)
                elif decision == "SELL":
                    self.trader.sell_market(self.symbol, self.trade_size)
                else:
                    print("[Action] Holding...")

                time.sleep(self.interval)

            except Exception as e:
                print(f"[Error] {e}")
                time.sleep(self.interval)

from utils.binance_trader import BinanceTrader
from utils.paper_trader import PaperTrader
from utils.trading_bot import TradingBot
from workflows.trading_pipeline import TradingPipeline

pipeline = TradingPipeline()   # your existing workflow


trader = PaperTrader(starting_balance=1000)   # simulation



bot = TradingBot(pipeline, trader, symbol="BTCUSDT", trade_size=0.001, interval=300)
bot.run()

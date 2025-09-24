from utils.binance_trader import  BinanceTrader


trader = BinanceTrader()
balance = trader.get_balance("USDT")
print("USDT Balance:", balance)



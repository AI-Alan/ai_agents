# main.py
from crew.crew_config import trading_crew
from memory_manager import MemoryManager

def run_pipeline(symbol="BTCUSDT"):
    memory = MemoryManager()

    # 🔑 Check if OHLCV data is already in memory
    df = memory.get(f"ohlcv_{symbol}")
    if df is None:
        raise ValueError(f"No OHLCV data found in memory for {symbol}. "
                         "Run your data fetcher first to store it.")

    # 🚀 Run crew pipeline
    result = trading_crew.kickoff(inputs={"symbol": symbol})
    print(result)

if __name__ == "__main__":
    run_pipeline()

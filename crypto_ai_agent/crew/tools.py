# crew/tools.py
from crewai.tools import tool
import pandas as pd
from memory_manager import MemoryManager

memory = MemoryManager()

@tool("generate_signals_tool")
def generate_signals_tool(symbol: str) -> str:
    """Generate trading signals for a given symbol using OHLCV data stored in memory."""
    df = memory.get(f"ohlcv_{symbol}")
    if df is None:
        return f"No OHLCV data found in memory for {symbol}."
    
    # --- Dummy ML signal generation (replace with your ML logic) ---
    df["signal"] = df["close"].pct_change().apply(lambda x: "buy" if x > 0 else "sell")
    memory.save(f"signals_{symbol}", df)
    
    return f"Signals generated and saved in memory for {symbol}."

@tool("backtest_tool")
def backtest_tool(symbol: str) -> str:
    """Run a simple backtest on signals stored in memory for a given symbol."""
    df = memory.get(f"signals_{symbol}")
    if df is None:
        return f"No signals found in memory for {symbol}."
    
    # --- Dummy backtest logic (replace with portfolio simulation) ---
    trades = (df["signal"] == "buy").sum()
    wins = (df["signal"].shift(1) == "buy").sum()
    roi = wins / max(trades, 1)
    
    result = {
        "symbol": symbol,
        "trades": trades,
        "win_rate": round(roi, 2),
        "roi": round(roi * 100, 2),
    }
    memory.save(f"backtest_{symbol}", result)
    
    return f"Backtest complete for {symbol}. Result: {result}"

@tool("summarize_tool")
def summarize_tool(symbol: str) -> str:
    """Summarize backtest results for a given symbol."""
    result = memory.get(f"backtest_{symbol}")
    if result is None:
        return f"No backtest results found in memory for {symbol}."
    
    return (
        f"Performance Summary for {symbol}: "
        f"Trades={result['trades']}, "
        f"Win Rate={result['win_rate']}, "
        f"ROI={result['roi']}%"
    )

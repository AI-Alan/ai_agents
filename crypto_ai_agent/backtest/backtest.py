# backtest.py
import pandas as pd

def backtest(df, signals, initial_balance=10000):
    balance = initial_balance
    position = 0  # 0 = no position, 1 = long
    entry_price = 0
    trade_log = []  # store trade details
    qty = None

    for ts, row in df.iterrows():
        signal = signals.loc[ts]
        price = row["close"]

        # Buy signal
        if signal == 1 and position == 0:
            position = 1
            entry_price = price
            qty = balance / price
            trade_log.append({
                "timestamp": ts,
                "action": "BUY",
                "price": price,
                "qty": qty,
                "balance": balance
            })

        # Sell signal
        elif signal == -1 and position == 1:
            profit = (price - entry_price) * qty
            balance += profit
            position = 0
            trade_log.append({
                "timestamp": ts,
                "action": "SELL",
                "price": price,
                "profit": profit,
                "balance": balance
            })

    # If position still open, close at last price
    if position == 1:
        final_price = df.iloc[-1]["close"]
        profit = (final_price - entry_price) * qty
        balance += profit
        trade_log.append({
            "timestamp": df.index[-1],
            "action": "FORCE SELL (EOD)",
            "price": final_price,
            "profit": profit,
            "balance": balance
        })

    trade_df = pd.DataFrame(trade_log)
    roi = (balance - initial_balance) / initial_balance * 100

    return balance, roi, trade_df


def summarize_performance(trade_df, initial_balance, final_balance):
    trades = trade_df[trade_df["action"].isin(["SELL", "FORCE SELL (EOD)"])].copy()
    num_trades = len(trades)
    wins = (trades["profit"] > 0).sum()
    losses = (trades["profit"] <= 0).sum()
    win_rate = (wins / num_trades * 100) if num_trades > 0 else 0
    avg_profit = trades["profit"].mean() if num_trades > 0 else 0
    max_drawdown = (trade_df["balance"].cummax() - trade_df["balance"]).max()

    roi = (final_balance - initial_balance) / initial_balance * 100

    return {
        "num_trades": num_trades,
        "win_rate": win_rate,
        "avg_profit": avg_profit,
        "max_drawdown": max_drawdown,
        "roi": roi
    }

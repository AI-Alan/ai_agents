import json
import csv
import os

class PaperTrader:
    def __init__(self, starting_balance=1000, base_asset="USDT", trade_asset="BTC", log_dir="logs"):
        self.balances = {
            base_asset: starting_balance,
            trade_asset: 0.0
        }
        self.base_asset = base_asset
        self.trade_asset = trade_asset
        self.order_history = []
        self.open_positions = []
        self.last_price = None
        self.realized_pnl = 0.0

        # 📂 Logging setup
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)
        self.trades_file = os.path.join(log_dir, "trades.csv")
        self.portfolio_file = os.path.join(log_dir, "portfolio.json")





        # Init trade CSV with header if new
        if not os.path.exists(self.trades_file):
            with open(self.trades_file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "timestamp", "side", "symbol", "price", "quantity",
                    "cost/proceeds", "pnl", "status"
                ])

    # --- existing methods (get_balance, get_current_price, set_price...) ---
    def update_price(self, price):
        """Update the current market price (e.g., from your analysis/crew)."""
        self.last_price = price

    def get_current_price(self):
        """Return the last known price (or raise error if not set)."""
        if self.last_price is None:
            raise ValueError("No market price set. Call update_price() first.")
        return self.last_price
    def _log_trade(self, order):
        """Append trade to CSV log"""
        with open(self.trades_file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                order["timestamp"],
                order["side"],
                order["symbol"],
                order["price"],
                order["quantity"],
                order.get("cost", order.get("proceeds", 0)),
                order.get("pnl", 0),
                order["status"]
            ])

    

    def _log_portfolio(self, symbol):
        """Save portfolio snapshot as JSON (append list)"""
        pf = self.portfolio_value(symbol)
        snapshot = {
            "timestamp": time.time(),
            "portfolio_value": pf["portfolio_value"],
            "base_balance": pf[self.base_asset],
            "trade_balance": pf[self.trade_asset],
            "price": pf["price"],
            "realized_pnl": pf["realized_pnl"]
        }

        # Append JSON list
        if os.path.exists(self.portfolio_file):
            with open(self.portfolio_file, "r+") as f:
                data = json.load(f)
                data.append(snapshot)
                f.seek(0)
                json.dump(data, f, indent=2)
        else:
            with open(self.portfolio_file, "w") as f:
                json.dump([snapshot], f, indent=2)

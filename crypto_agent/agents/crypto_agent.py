# agents/crypto_agent.py
"""
Agent orchestrator:
- wires together MarketDataAdapter, CrewReasoner, RiskManager, Executor, Logger
- contains a simple single-cycle loop that fetches data, asks the reasoner,
  applies risk adjustments, executes the action and logs results.
"""

from typing import Optional, List
import time
from datetime import datetime
from data.market_data import MarketDataAdapter
from agents.reasoner import CrewReasoner
from agents.risk_manager import RiskManager
from execution.mock_executor import MockExecutor
from utils.logger import TradeLogger
from dataclasses import asdict

class CryptoAgent:
    def __init__(
        self,
        symbol: str = "BTC/USDT",
        cash: float = 10000.0,
        data_adapter: Optional[MarketDataAdapter] = None,
        reasoner: Optional[CrewReasoner] = None,
        risk_manager: Optional[RiskManager] = None,
        executor: Optional[MockExecutor] = None,
        logger: Optional[TradeLogger] = None,
        loop_delay: float = 5.0,
    ):
        self.symbol = symbol
        self.cash = cash
        self.data_adapter = data_adapter or MarketDataAdapter(symbol=self.symbol)
        self.reasoner = reasoner or CrewReasoner()
        self.risk_manager = risk_manager or RiskManager()
        self.executor = executor or MockExecutor()
        self.logger = logger or TradeLogger()
        self.loop_delay = loop_delay
        self.running = False

    def _single_cycle(self):
        # 1) fetch recent market data
        candles = self.data_adapter.get_recent_candles(limit=30)

        # 2) get current positions (from executor)
        positions = list(self.executor.positions.values())

        # 3) ask the reasoner for an action
        proposed_action = self.reasoner.decide(candles=candles, positions=positions, cash=self.cash)

        # 4) apply risk management adjustments
        adjusted_action = self.risk_manager.adjust(proposed_action, self.cash)

        # 5) basic safety checks
        if adjusted_action.type in ("buy", "sell") and adjusted_action.size <= 0:
            # convert to hold if size is zero or negative
            adjusted_action.type = "hold"
            adjusted_action.reason = (adjusted_action.reason or "") + " | converted_zero_size_to_hold"

        # 6) execute the trade
        exec_result = self.executor.place_order(adjusted_action)

        # 7) naively update cash for demo (not realistic for production)
        if exec_result.get("status") == "filled":
            filled = exec_result.get("filled_size", 0.0)
            if adjusted_action.type == "buy":
                self.cash -= filled
            elif adjusted_action.type == "sell":
                self.cash += filled

        # 8) log the decision & execution
        log_entry = {
            "timestamp": int(time.time()),
            "proposed_action": asdict(proposed_action),
            "adjusted_action": asdict(adjusted_action),
            "exec_result": exec_result,
            "cash": self.cash,
            "positions": [asdict(p) for p in self.executor.positions.values()],
            "candles_snapshot": [asdict(c) for c in candles[-6:]],
        }
        self.logger.log(log_entry)

        # 9) user-visible print
        now = datetime.fromtimestamp(log_entry["timestamp"]).isoformat()
        print(f"[{now}] Proposed: {proposed_action.type} | Adjusted: {adjusted_action.type} | Exec: {exec_result.get('status')} | Cash: {self.cash:.2f}")

    def start(self, cycles: Optional[int] = None):
        self.running = True
        count = 0
        try:
            while self.running:
                self._single_cycle()
                count += 1
                if cycles is not None and count >= cycles:
                    break
                time.sleep(self.loop_delay)
        except KeyboardInterrupt:
            print("Agent stopped by user (KeyboardInterrupt)")
        finally:
            self.running = False

    def stop(self):
        self.running = False

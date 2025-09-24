from crewai import Crew
from agents.reasoning_agent import ReasoningAgent
from tasks.analyze_market import AnalyzeMarketTask
from tasks.generate_signal import GenerateSignalTask
from utils.data_fetcher import DataFetcher

class TradingPipeline:
    def __init__(self, exchange_name="binance"):
        self.reasoning_agent = ReasoningAgent().get_agent()
        self.data_fetcher = DataFetcher(exchange_name)

    def run(self, symbol="BTC/USDT", timeframe="1h", limit=50):
        # Step 1: Fetch real-time data
        market_data = self.data_fetcher.fetch_market_summary(symbol, timeframe, limit)

        # Step 2: Analyze reasoning
        analyze_task = AnalyzeMarketTask(self.reasoning_agent, market_data).get_task()
        crew = Crew(agents=[self.reasoning_agent], tasks=[analyze_task], verbose=True)
        reasoning_result = crew.kickoff()
        reasoning_summary = getattr(reasoning_result, "raw", str(reasoning_result))

        # Step 3: Generate trading signal
        signal_task = GenerateSignalTask(self.reasoning_agent, reasoning_summary).get_task()
        crew2 = Crew(agents=[self.reasoning_agent], tasks=[signal_task], verbose=False)
        signal_result = crew2.kickoff()

        return {
            "market_data": market_data,
            "reasoning": reasoning_summary,
            "signal": getattr(signal_result, "raw", str(signal_result))
        }

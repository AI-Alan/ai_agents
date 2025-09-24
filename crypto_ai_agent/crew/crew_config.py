# crew/crew_config.py
from crewai import Agent, Task, Crew
from crew.tools import generate_signals_tool, backtest_tool, summarize_tool
import os
from dotenv import load_dotenv
import litellm

# --- LLM Setup ---
load_dotenv()
litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}
gemini_llm = "gemini/gemini-2.5-flash"

# --- Agents ---
ml_agent = Agent(
    role="ML Trading Strategist",
    goal="Generate ML-based trading signals from OHLCV data in memory.",
    backstory="You analyze crypto price data with ML models.",
    tools=[generate_signals_tool],
    llm=gemini_llm,
    verbose=True,
)

backtest_agent = Agent(
    role="Backtest Analyst",
    goal="Evaluate ML signals by simulating trades stored in memory.",
    backstory="You run realistic portfolio simulations to validate trading strategies.",
    tools=[backtest_tool, summarize_tool],
    llm=gemini_llm,
    verbose=True,
)

# --- Tasks ---
generate_signals_task = Task(
    description="Generate trading signals for {symbol} from OHLCV dataframe stored in memory.",
    expected_output="Signals have been generated and saved in memory for {symbol}.",
    agent=ml_agent,
)

backtest_task = Task(
    description="Run backtest on signals stored in memory for {symbol} and return summary.",
    expected_output="Performance summary including portfolio, ROI, win rate, drawdown, etc.",
    agent=backtest_agent,
)

# --- Crew ---
trading_crew = Crew(
    agents=[ml_agent, backtest_agent],
    tasks=[generate_signals_task, backtest_task],
    verbose=True,
)

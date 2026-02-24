from google.adk import Agent
from model_config import shared_model
from google.adk.tools import google_search
import tools.benchmark_tools as btool


# Plain functions (NO decorators)

def compute_spending_cap(income: float, savings_rate: float = 20.0) -> float:
    return btool.compute_spending_cap(income, savings_rate)


def validate_user_limit(user_limit: float, benchmark_limit: float) -> dict:
    return btool.validate_user_limit(user_limit, benchmark_limit)


def extract_numeric_insights(search_results: str) -> dict:
    return btool.extract_numeric_insights(search_results)


def benchmark_score(user_data: dict, benchmark_data: dict) -> float:
    return btool.benchmark_score(user_data, benchmark_data)


benchmark_agent = Agent(
    name="BenchmarkAgent",
    model="gemini-2.0-flash",
    description="Adaptive Benchmark & Spending Cap Agent",
    instruction="""
Determine the effective spending cap for the user.

1. If income exists, compute recommended cap.
2. If user_defined_spending_limit exists, validate it.
3. If income missing, use google_search to fetch national averages.
4. Return structured benchmark JSON.
""",
    tools=[
        compute_spending_cap,
        validate_user_limit,
        extract_numeric_insights,
        benchmark_score,
        google_search
    ]
)

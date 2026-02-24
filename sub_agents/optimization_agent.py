from google.adk import Agent
from model_config import shared_model
import tools.financial_tools as ftool


def generate_budget_reallocation(expense_dict: dict, benchmark_data: dict) -> dict:
    return ftool.generate_budget_reallocation(expense_dict, benchmark_data)


def project_annual_savings(current_data: dict, optimized_data: dict) -> float:
    return ftool.project_annual_savings(current_data, optimized_data)


def calculate_compound_growth(investment: float, years: int, rate: float) -> float:
    return ftool.calculate_compound_growth(investment, years, rate)


optimization_agent = Agent(
    name="OptimizationAgent",
    model="gemini-2.0-flash",
    description="Financial Optimization & Strategy Agent",
    instruction="""
Optimize financial allocation.

1. Suggest budget reallocation.
2. Project annual savings increase.
3. Calculate 5-year investment growth.
Return optimized financial projection JSON.
""",
    tools=[
        generate_budget_reallocation,
        project_annual_savings,
        calculate_compound_growth
    ]
)

from google.adk import Agent
from model_config import shared_model
import tools.financial_tools as ftool


def calculate_savings_rate(income: float, total_expenses: float) -> float:
    return ftool.calculate_savings_rate(income, total_expenses)


def category_risk_score(expense_dict: dict) -> dict:
    return ftool.category_risk_score(expense_dict)


def detect_spending_outliers(expense_dict: dict) -> list:
    return ftool.detect_spending_outliers(expense_dict)


def simulate_emergency_scenario(income: float, total_expenses: float) -> dict:
    return ftool.simulate_emergency_scenario(income, total_expenses)


def generate_risk_index(metrics: dict) -> float:
    return ftool.generate_risk_index(metrics)


risk_agent = Agent(
    name="RiskAnalysisAgent",
    model="gemini-2.0-flash",
    description="Financial Risk & Behavioral Analysis Agent",
    instruction="""
Compute a full financial risk profile.

1. Calculate savings rate.
2. Detect high-risk categories.
3. Run emergency stress test.
4. Generate overall risk score (0-100).
Return structured JSON.
""",
    tools=[
        calculate_savings_rate,
        category_risk_score,
        detect_spending_outliers,
        simulate_emergency_scenario,
        generate_risk_index
    ]
)

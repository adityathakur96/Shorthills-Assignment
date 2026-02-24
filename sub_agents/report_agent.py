from google.adk import Agent
from model_config import shared_model
import tools.report_tools as rtool


def generate_markdown_report(data: dict) -> str:
    return rtool.generate_markdown_report(data)


def assign_financial_grade(score: float) -> str:
    return rtool.assign_financial_grade(score)


def generate_json_summary(data: dict) -> dict:
    return rtool.generate_json_summary(data)


def generate_action_plan(risk_profile: dict) -> list:
    return rtool.generate_action_plan(risk_profile)


report_agent = Agent(
    name="ReportAgent",
    model="gemini-2.0-flash",
    description="Financial Report Generator Agent",
    instruction="""
Generate final structured financial report.

1. Assign grade.
2. Generate action plan.
3. Produce markdown report.
4. Return structured JSON summary.
""",
    tools=[
        generate_markdown_report,
        assign_financial_grade,
        generate_json_summary,
        generate_action_plan
    ]
)

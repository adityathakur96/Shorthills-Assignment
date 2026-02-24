from google.adk import Agent
from model_config import shared_model
from dotenv import load_dotenv

from sub_agents.benchmark_agent import benchmark_agent
from sub_agents.risk_analysis_agent import risk_agent
from sub_agents.optimization_agent import optimization_agent
from sub_agents.report_agent import report_agent

load_dotenv()

root_agent = Agent(
    name="FinancialAdvisorRoot",
    model="gemini-2.0-flash",
    description="Root Orchestrator for AI Spend Intelligence System",
    instruction="""
Coordinate all sub-agents:

1. Call BenchmarkAgent.
2. Call RiskAnalysisAgent.
3. If risk_score > 70, call OptimizationAgent.
4. Pass final data to ReportAgent.
Return only the final structured JSON output.
""",
    sub_agents=[
        benchmark_agent,
        risk_agent,
        optimization_agent,
        report_agent
    ]
)

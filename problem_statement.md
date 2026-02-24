# AI Spend Intelligence & Risk Advisor

Build a production-grade multi-agent system using Google ADK that:
1. Analyzes user financial data.
2. Benchmarks spending against real-world standards (via `google_search`).
3. Computes a primary financial risk index (0-100) and performs stress tests.
4. Generates an intelligent optimization report and action plan.

## Architecture & Components
- **Root Agent**: Orchestrates data flow and manages the optimization loop.
- **Benchmark Agent**: Fetches and compares regional financial data.
- **Risk Analysis Agent**: Evaluates financial stability and category risks.
- **Optimization Agent**: Iteratively refines high-risk profiles.
- **Report Agent**: Produces final Markdown and JSON summaries.

## Success Criteria
- Validated orchestration across Root and 4 Sub-agents.
- Real-world benchmark integration using `google_search`.
- Structured output in both human-readable (MD) and machine-readable (JSON) formats.

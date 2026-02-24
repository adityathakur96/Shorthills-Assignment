# AI Spend Intelligence & Risk Advisor

## Overview
A production-grade multi-agent system built with **Google ADK** that analyzes a user's financial data. The system benchmarks spending against real-world standards (via `google_search`), computes a primary financial risk index, and generates a structured optimization action report.

---

## Phase 1: Environment Setup
1. **Create Project Folder**: Ensure you are in the project root `Shorthills/`.
2. **Create and Activate Virtual Environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
4. **Configuration**:
   - Create a `.env` file in the root: `GOOGLE_API_KEY=your_key_here`
   - Create a `.gitignore` file and add `.env`, `venv/`, and `__pycache__/`.

---

## Phase 2: Implementation
1. **Scaffold**: The project follows a modular structure:
   - `agent.py`: Root Orchestrator agent.
   - `sub_agents/`: Directory containing specialized sub-agents:
     - `benchmark_agent.py`: National average comparisons.
     - `risk_analysis_agent.py`: Risk scoring and stress testing.
     - `optimization_agent.py`: Budget reallocation strategies.
     - `report_agent.py`: Final report generation.
   - `tools/`: Atomic tools for financial math, search, and reporting.
2. **Implement Tools**: All tools in `tools/` use typed arguments and docstrings for ADK compatibility.
3. **Build Agents**: Each agent is configured with a specific `instruction` set and relevant `tools` or `sub_agents`.

---

## Phase 3: Testing & Running
Run commands from the project root.

1. **CLI Mode**: 
   ```powershell
   adk run .
   ```
   *Interactive command-line chat for financial analysis.*

2. **Web Mode**:
   ```powershell
   adk web .
   ```
   *Launches a browser-based UI for visual testing.*

---

## Constraints & Rules
- **Framework**: Built exclusively using **Google ADK**.
- **Model**: Standardized on `gemini-2.0-flash` (Stable).
- **Tools**: Integrated with the built-in `google_search` tool for real-world benchmarking.
- **Safety**: `.env` and API keys are excluded from version control via `.gitignore`.

---

## Submission & Approach
**Architecture Summary (Approach)**:
The system employs a hierarchical "Root-and-Sub" architecture. The `FinancialAdvisorRoot` agent acts as the primary orchestrator, managing the sequential and conditional flow of specialized agents. First, the `BenchmarkAgent` uses `google_search` to fetch real-world financial averages for the user's region. Simultaneously, the `RiskAnalysisAgent` computes a weighted 0-100 risk score based on expense categories and income. If the risk score exceeds 70, a conditional loop triggers the `OptimizationAgent` to iteratively propose budget reallocations. Finally, the `ReportAgent` aggregates all insights into structured Markdown and JSON outputs. This modular design ensures clear separation of concerns, where each agent acts as a domain expert, while the root agent maintains the global state and logic flow. 

---

## Troubleshooting Quota Limits
If you encounter `429 RESOURCE_EXHAUSTED` errors (Gemini Free Tier limit), the system has been configured with `HttpRetryOptions` in `model_config.py`. It will automatically wait and retry. Alternatively, wait 60 seconds before submitting a new query.

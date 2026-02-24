from typing import Dict, List


# --------------------------------------------------
# Savings Rate
# --------------------------------------------------

def calculate_savings_rate(income: float, total_expenses: float) -> float:
    """Calculates savings rate as percentage of income."""
    if income <= 0:
        return 0.0

    savings = income - total_expenses
    savings_rate = (savings / income) * 100
    return round(savings_rate, 2)


# --------------------------------------------------
# Category Risk Score
# --------------------------------------------------

def category_risk_score(expense_dict: Dict[str, float]) -> Dict[str, float]:
    """Calculates weighted risk per category."""
    total = sum(expense_dict.values())
    if total <= 0:
        return {}

    risk_weights = {
        "entertainment": 1.5,
        "shopping": 1.5,
        "food": 1.2,
        "rent": 0.8,
        "housing": 0.8,
        "transport": 1.0
    }

    results = {}
    for cat, val in expense_dict.items():
        percentage = (val / total) * 100
        weight = risk_weights.get(cat.lower(), 1.0)
        weighted_score = percentage * weight
        results[cat] = round(weighted_score, 2)

    return results


# --------------------------------------------------
# Outlier Detection
# --------------------------------------------------

def detect_spending_outliers(expense_dict: Dict[str, float]) -> List[str]:
    """Detects high allocation categories (>25% except rent)."""
    total = sum(expense_dict.values())
    if total <= 0:
        return []

    outliers = []
    for cat, val in expense_dict.items():
        percentage = (val / total) * 100
        if percentage > 25 and cat.lower() not in ["rent", "housing", "mortgage"]:
            outliers.append(cat)

    return outliers


# --------------------------------------------------
# Emergency Simulation
# --------------------------------------------------

def simulate_emergency_scenario(income: float, total_expenses: float) -> dict:
    """Simulates 20% income drop and calculates resilience."""
    if income <= 0:
        return {
            "original_income": income,
            "stressed_income": 0.0,
            "monthly_deficit": total_expenses,
            "cash_runway_months": 0.0,
            "resilience_status": "CRITICAL"
        }

    stressed_income = income * 0.8
    deficit = total_expenses - stressed_income

    cash_runway = (
        round(stressed_income / total_expenses, 2)
        if total_expenses > 0 else 0.0
    )

    return {
        "original_income": income,
        "stressed_income": round(stressed_income, 2),
        "monthly_deficit": round(deficit, 2) if deficit > 0 else 0.0,
        "cash_runway_months": cash_runway,
        "resilience_status": "CRITICAL" if deficit > 0 else "STABLE"
    }


# --------------------------------------------------
# Risk Index Aggregation
# --------------------------------------------------

def generate_risk_index(metrics: dict) -> float:
    """Generates overall risk score (0–100)."""

    savings_rate = metrics.get("savings_rate", 0)
    stress_status = metrics.get("stress_test_result", {}).get("resilience_status")
    outliers = metrics.get("outliers", [])

    # Low savings = high risk
    savings_factor = max(0, 30 - savings_rate) * 1.5

    # Stress failure = high risk
    stress_factor = 30 if stress_status == "CRITICAL" else 0

    # Spending outliers
    outlier_factor = len(outliers) * 8

    total_score = savings_factor + stress_factor + outlier_factor

    return min(100.0, round(total_score, 2))


# --------------------------------------------------
# Budget Optimization
# --------------------------------------------------

def generate_budget_reallocation(
    expense_dict: Dict[str, float],
    benchmark_data: Dict[str, float]
) -> Dict[str, float]:
    """Redistributes budget closer to benchmark."""

    total_user = sum(expense_dict.values())
    total_benchmark = sum(benchmark_data.values())

    if total_user <= 0 or total_benchmark <= 0:
        return expense_dict

    optimized = {}

    for cat, amount in expense_dict.items():
        bench_ratio = (
            benchmark_data.get(cat, 0) / total_benchmark
        )

        target_amount = total_user * bench_ratio
        optimized[cat] = round(min(amount, target_amount), 2)

    return optimized


# --------------------------------------------------
# Savings Projection
# --------------------------------------------------

def project_annual_savings(
    current_data: dict,
    optimized_data: Dict[str, float]
) -> float:
    """Projects annual savings difference."""

    income = current_data.get("income", 0)
    current_expenses = current_data.get("total_expenses", 0)

    optimized_expenses = sum(optimized_data.values())

    current_monthly_savings = income - current_expenses
    optimized_monthly_savings = income - optimized_expenses

    annual_diff = (optimized_monthly_savings - current_monthly_savings) * 12

    return round(annual_diff, 2)


# --------------------------------------------------
# Compound Growth
# --------------------------------------------------

def calculate_compound_growth(
    investment: float,
    years: int,
    rate: float
) -> float:
    """Calculates compound growth projection."""
    if investment <= 0 or years <= 0:
        return 0.0

    return round(investment * (1 + rate / 100) ** years, 2)

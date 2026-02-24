import re


# --------------------------------------------------
# Spending Cap Calculation
# --------------------------------------------------

def compute_spending_cap(income: float, savings_rate: float) -> float:
    """
    Computes a recommended spending cap.

    savings_rate should be percentage (e.g., 20 for 20%).
    """
    if income <= 0:
        return 0.0

    savings_rate = max(0.0, min(savings_rate, 100.0))
    return round(income * (1 - (savings_rate / 100)), 2)


# --------------------------------------------------
# User Limit Validation
# --------------------------------------------------

def validate_user_limit(user_limit: float, benchmark_limit: float) -> dict:
    """
    Validates user-defined spending limit.
    """

    if benchmark_limit <= 0:
        return {
            "user_limit": user_limit,
            "benchmark_limit": benchmark_limit,
            "difference_percent": 0.0,
            "is_within_benchmark": False,
            "advice": "Benchmark data unavailable."
        }

    diff_percent = ((user_limit - benchmark_limit) / benchmark_limit) * 100
    is_safe = user_limit <= benchmark_limit * 1.1  # 10% tolerance

    return {
        "user_limit": user_limit,
        "benchmark_limit": benchmark_limit,
        "difference_percent": round(diff_percent, 2),
        "is_within_benchmark": is_safe,
        "advice": (
            "Your limit is realistic."
            if is_safe
            else "Your limit exceeds recommended benchmark by a significant margin."
        )
    }


# --------------------------------------------------
# Numeric Extraction from Google Search
# --------------------------------------------------

def extract_numeric_insights(search_results: str) -> dict:
    """
    Extracts numeric insights from search results.

    Supports:
    - $50,000
    - ₹10,00,000
    - 20%
    """

    if not search_results:
        return {
            "potential_incomes": [],
            "potential_savings_rates": [],
            "median_income_guess": 0.0,
            "recommended_savings_guess": 20.0
        }

    # Currency regex ($ or ₹)
    currency_pattern = r'[\$₹]\s?(\d{1,3}(?:,\d{2,3})*(?:\.\d{1,2})?)'
    percent_pattern = r'(\d{1,2}(?:\.\d{1,2})?)\s?%'

    currencies = re.findall(currency_pattern, search_results)
    percentages = re.findall(percent_pattern, search_results)

    found_amounts = []
    for c in currencies:
        try:
            found_amounts.append(float(c.replace(',', '')))
        except:
            continue

    found_rates = []
    for p in percentages:
        try:
            found_rates.append(float(p))
        except:
            continue

    return {
        "potential_incomes": found_amounts,
        "potential_savings_rates": found_rates,
        "median_income_guess": found_amounts[0] if found_amounts else 0.0,
        "recommended_savings_guess": found_rates[0] if found_rates else 20.0
    }


# --------------------------------------------------
# Benchmark Alignment Score
# --------------------------------------------------

def benchmark_score(user_data: dict, benchmark_data: dict) -> float:
    """
    Computes benchmark alignment score (0–100).

    100 = perfect match
    0 = extreme deviation
    """

    total_user = sum(user_data.values())
    total_bench = sum(benchmark_data.values())

    if total_user <= 0 or total_bench <= 0:
        return 0.0

    total_error = 0.0
    category_count = 0

    for cat, amount in user_data.items():
        u_p = (amount / total_user) * 100
        b_amount = benchmark_data.get(cat, 0.0)
        b_p = (b_amount / total_bench) * 100 if total_bench > 0 else 0

        total_error += abs(u_p - b_p)
        category_count += 1

    if category_count == 0:
        return 0.0

    avg_error = total_error / category_count

    score = max(0.0, 100 - avg_error)
    return round(score, 2)

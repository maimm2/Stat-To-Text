import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with fiber internet have utility costs greater than $100."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["utility_cost"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households have utility_cost > 100."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} fiber households violate (utility_costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household with zero vehicles."""
    condition = (df["vehicle_count"] == 0)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} household(s) with zero vehicles."
    else:
        expl = "No household has zero vehicles."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households have a monthly income above $5,000."""
    income = df["monthly_income_k"] * 1000
    condition = income > 5000
    truth = condition.sum() > len(df) / 2
    expl = f"{condition.sum()} out of {len(df)} households have income > $5,000."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a household has six members, its rent does not exceed $1.9k per month."""
    subset = df[df["household_size"] == 6]
    condition = subset["rent_k"] <= 1.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} six‑member households have rent_k ≤ 1.9."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} six‑member households exceed rent limit (rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No urban household uses cable internet."""
    urban = df[df["region"] == "urban"]
    condition = urban["internet_type"] != "cable"
    truth = condition.all()
    if truth:
        expl = f"No urban household uses cable internet."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban household(s) use cable internet."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with rent below $1.0k have utility costs of at least $150."""
    subset = df[df["rent_k"] < 1.0]
    condition = subset["utility_cost"] >= 150
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent_k < 1.0 have utility_cost ≥ 150."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (utility_costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one suburban household that uses satellite internet."""
    condition = (df["region"] == "suburban") & (df["internet_type"] == "satellite")
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} suburban household(s) using satellite internet."
    else:
        expl = "No suburban household uses satellite internet."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most households own three vehicles."""
    condition = df["vehicle_count"] == 3
    truth = condition.sum() > len(df) / 2
    expl = f"{condition.sum()} out of {len(df)} households own three vehicles."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a household’s monthly income is $10k or more, its utility cost is at least $109.2."""
    subset = df[df["monthly_income_k"] >= 10]
    condition = subset["utility_cost"] >= 109.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑income households meet the utility cost threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} high‑income households violate (utility_costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All suburban households have rent between $0.9k and $2.5k inclusive."""
    subset = df[df["region"] == "suburban"]
    condition = subset["rent_k"].between(0.9, 2.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households have rent_k in [0.9, 2.5]."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban households violate (rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household where utility cost exceeds $200."""
    truth = (df["utility_cost"] > 200).any()
    if truth:
        expl = f"Found { (df['utility_cost'] > 200).sum() } household(s) with utility_cost > 200."
    else:
        expl = "No household has utility_cost > 200."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a household uses cable internet, its size is at most six members."""
    subset = df[df["internet_type"] == "cable"]
    condition = subset["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cable‑internet households have size ≤ 6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cable‑internet households exceed size limit (sizes: {viol['household_size'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No household has both rent below $1.0k and cable internet."""
    condition = ~((df["rent_k"] < 1.0) & (df["internet_type"] == "cable"))
    truth = condition.all()
    if truth:
        expl = "No household combines rent_k < 1.0 with cable internet."
    else:
        viol = df[(df["rent_k"] < 1.0) & (df["internet_type"] == "cable")]
        expl = f"{len(viol)} household(s) violate (rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most households have utility costs above $110."""
    condition = df["utility_cost"] > 110
    truth = condition.sum() > len(df) / 2
    expl = f"{condition.sum()} out of {len(df)} households have utility_cost > 110."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a household is in an urban region, its rent is at least $1.0k."""
    subset = df[df["region"] == "urban"]
    condition = subset["rent_k"] >= 1.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} urban households have rent_k ≥ 1.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} urban households violate (rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with zero vehicles have utility costs of at least $172.2."""
    subset = df[df["vehicle_count"] == 0]
    condition = subset["utility_cost"] >= 172.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} zero‑vehicle households meet the utility cost threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} zero‑vehicle households violate (utility_costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one household with monthly income below $4.0k."""
    truth = (df["monthly_income_k"] < 4).any()
    if truth:
        expl = f"Found { (df['monthly_income_k'] < 4).sum() } household(s) with income < $4k."
    else:
        expl = "No household has income below $4k."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household has two members, its rent is between $1.0k and $2.0k inclusive."""
    subset = df[df["household_size"] == 2]
    condition = subset["rent_k"].between(1.0, 2.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} two‑member households have rent_k in [1.0, 2.0]."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} two‑member households violate (rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most households are located in either suburban or rural regions."""
    condition = df["region"].isin(["suburban", "rural"])
    truth = condition.sum() > len(df) / 2
    expl = f"{condition.sum()} out of {len(df)} households are suburban or rural."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No household has both monthly income above $12k and rent below $1.0k."""
    condition = ~((df["monthly_income_k"] > 12) & (df["rent_k"] < 1.0))
    truth = condition.all()
    if truth:
        expl = "No household combines income > $12k with rent_k < 1.0."
    else:
        viol = df[(df["monthly_income_k"] > 12) & (df["rent_k"] < 1.0)]
        expl = f"{len(viol)} household(s) violate (income_k: {viol['monthly_income_k'].tolist()}, rent_k: {viol['rent_k'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_54.csv")
    # Convert columns that should be numeric
    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    checks = [
        (1, stmt_1),
        (2, stmt_2),
        (3, stmt_3),
        (4, stmt_4),
        (5, stmt_5),
        (6, stmt_6),
        (7, stmt_7),
        (8, stmt_8),
        (9, stmt_9),
        (10, stmt_10),
        (11, stmt_11),
        (12, stmt_12),
        (13, stmt_13),
        (14, stmt_14),
        (15, stmt_15),
        (16, stmt_16),
        (17, stmt_17),
        (18, stmt_18),
        (19, stmt_19),
        (20, stmt_20),
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
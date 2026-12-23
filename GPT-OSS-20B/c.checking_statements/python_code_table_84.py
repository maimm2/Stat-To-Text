import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with household_size <=2 have rent_k <=2.7."""
    subset = df[df["household_size"] <= 2]
    condition = subset["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with size <=2 have rent_k <=2.7."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households with size <=2 violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household with monthly_income_k greater than 10.0."""
    truth = (df["monthly_income_k"] > 10.0).any()
    if truth:
        count = (df["monthly_income_k"] > 10.0).sum()
        expl = f"{count} household(s) have monthly_income_k > 10.0."
    else:
        expl = "No household has monthly_income_k > 10.0."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households (10 out of 15) have utility_cost greater than 140."""
    total = len(df)
    count = (df["utility_cost"] > 140).sum()
    truth = (total == 15 and count >= 10)
    if truth:
        expl = f"Out of 15 households, {count} have utility_cost > 140."
    else:
        expl = f"Condition not met: total={total}, >140={count}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No household has vehicle_count greater than 3."""
    truth = (df["vehicle_count"] <= 3).all()
    if truth:
        expl = "All households have vehicle_count <= 3."
    else:
        viol = df[df["vehicle_count"] > 3]
        expl = f"{len(viol)} household(s) have vehicle_count > 3."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a household has vehicle_count 0, then its rent_k is at most 2.7."""
    subset = df[df["vehicle_count"] == 0]
    condition = subset["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with vehicle_count 0 have rent_k <= 2.7."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} household(s) with vehicle_count 0 violate the rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one household with utility_cost less than 100."""
    truth = (df["utility_cost"] < 100).any()
    if truth:
        count = (df["utility_cost"] < 100).sum()
        expl = f"{count} household(s) have utility_cost < 100."
    else:
        expl = "No household has utility_cost < 100."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All rural households have monthly_income_k greater than 3.0."""
    subset = df[df["region"] == "rural"]
    condition = subset["monthly_income_k"] > 3.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural households have monthly_income_k > 3.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} rural household(s) violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All suburban households have monthly_income_k between 5 and 10."""
    subset = df[df["region"] == "suburban"]
    condition = subset["monthly_income_k"].between(5, 10, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households have monthly_income_k between 5 and 10."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban household(s) violate the rule."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No household has rent_k greater than 3.0."""
    truth = (df["rent_k"] <= 3.0).all()
    if truth:
        expl = "All households have rent_k <= 3.0."
    else:
        viol = df[df["rent_k"] > 3.0]
        expl = f"{len(viol)} household(s) have rent_k > 3.0."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a household has internet_type fiber, then its utility_cost is at least 90."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["utility_cost"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households have utility_cost >= 90."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} fiber household(s) violate the rule."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household with vehicle_count 3."""
    truth = (df["vehicle_count"] == 3).any()
    if truth:
        count = (df["vehicle_count"] == 3).sum()
        expl = f"{count} household(s) have vehicle_count 3."
    else:
        expl = "No household has vehicle_count 3."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with monthly_income_k less than 5 have internet_type fiber."""
    subset = df[df["monthly_income_k"] < 5]
    condition = subset["internet_type"] == "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with monthly_income_k < 5 have internet_type fiber."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} household(s) with monthly_income_k < 5 violate the rule."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most households (14 out of 15) have utility_cost less than 200."""
    total = len(df)
    count = (df["utility_cost"] < 200).sum()
    truth = (total == 15 and count >= 14)
    if truth:
        expl = f"Out of 15 households, {count} have utility_cost < 200."
    else:
        expl = f"Condition not met: total={total}, <200={count}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No household has utility_cost less than 90."""
    truth = (df["utility_cost"] >= 90).all()
    if truth:
        expl = "All households have utility_cost >= 90."
    else:
        viol = df[df["utility_cost"] < 90]
        expl = f"{len(viol)} household(s) have utility_cost < 90."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a household has internet_type satellite, then its vehicle_count is 1 or 0."""
    subset = df[df["internet_type"] == "satellite"]
    condition = subset["vehicle_count"].isin([0, 1])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} satellite households have vehicle_count 0 or 1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} satellite household(s) violate the rule."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one household with rent_k greater than 2.5."""
    truth = (df["rent_k"] > 2.5).any()
    if truth:
        count = (df["rent_k"] > 2.5).sum()
        expl = f"{count} household(s) have rent_k > 2.5."
    else:
        expl = "No household has rent_k > 2.5."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with vehicle_count 2 have rent_k <=2.7."""
    subset = df[df["vehicle_count"] == 2]
    condition = subset["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with vehicle_count 2 have rent_k <= 2.7."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} household(s) with vehicle_count 2 violate the rule."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No household has monthly_income_k less than 3.0."""
    truth = (df["monthly_income_k"] >= 3.0).all()
    if truth:
        expl = "All households have monthly_income_k >= 3.0."
    else:
        viol = df[df["monthly_income_k"] < 3.0]
        expl = f"{len(viol)} household(s) have monthly_income_k < 3.0."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a household has internet_type dsl, then its monthly_income_k is at least 9.0."""
    subset = df[df["internet_type"] == "dsl"]
    condition = subset["monthly_income_k"] >= 9.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} dsl households have monthly_income_k >= 9.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} dsl household(s) violate the rule."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household with utility_cost greater than 190."""
    truth = (df["utility_cost"] > 190).any()
    if truth:
        count = (df["utility_cost"] > 190).sum()
        expl = f"{count} household(s) have utility_cost > 190."
    else:
        expl = "No household has utility_cost > 190."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_84.csv")

    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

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
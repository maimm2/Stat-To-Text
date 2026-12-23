import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with internet_type fiber pay rent of 1.5k or less."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["rent_k"] <= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have rent <= 1.5."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All households with internet_type cable have utility_cost of at least 147.2."""
    cable = df[df["internet_type"] == "cable"]
    condition = cable["utility_cost"] >= 147.2
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable households have utility_cost >= 147.2."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable households violate the rule (utility_cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households in rural region have monthly_income_k of 8.4 or more."""
    rural = df[df["region"] == "rural"]
    condition = rural["monthly_income_k"] >= 8.4
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have monthly_income_k >= 8.4."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate the rule (monthly_income_k: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with household_size 1 have internet_type dsl or fiber."""
    size1 = df[df["household_size"] == 1]
    condition = size1["internet_type"].isin(["dsl", "fiber"])
    truth = condition.all()
    if truth:
        expl = f"All {len(size1)} households of size 1 have internet_type dsl or fiber."
    else:
        viol = size1[~condition]
        expl = f"{len(viol)} households of size 1 violate the rule (internet_type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with vehicle_count 0 have utility_cost of 220.5k or less."""
    zero_vehicle = df[df["vehicle_count"] == 0]
    condition = zero_vehicle["utility_cost"] <= 220.5
    truth = condition.all()
    if truth:
        expl = f"All {len(zero_vehicle)} households with 0 vehicles have utility_cost <= 220.5."
    else:
        viol = zero_vehicle[~condition]
        expl = f"{len(viol)} households with 0 vehicles violate the rule (utility_cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with monthly_income_k greater than 10 have rent_k of 2.8k or less."""
    high_income = df[df["monthly_income_k"] > 10]
    condition = high_income["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with monthly_income_k > 10 have rent_k <= 2.8."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households with monthly_income_k > 10 violate the rule (rent_k: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with internet_type satellite have monthly_income_k of 9 or more."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["monthly_income_k"] >= 9
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have monthly_income_k >= 9."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (monthly_income_k: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with internet_type satellite have rent_k of 2.8k or less."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have rent_k <= 2.8."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (rent_k: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with internet_type satellite have utility_cost of 211.1k or less."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["utility_cost"] <= 211.1
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have utility_cost <= 211.1."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (utility_cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with internet_type satellite have household_size of 5 or less."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["household_size"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have household_size <= 5."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (household_size: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with internet_type satellite have vehicle_count of 3 or fewer."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have vehicle_count <= 3."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (vehicle_count: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most households have internet_type cable or fiber."""
    total = len(df)
    cable_fiber = df[df["internet_type"].isin(["cable", "fiber"])]
    proportion = len(cable_fiber) / total
    truth = proportion > 0.5
    if truth:
        expl = f"{len(cable_fiber)} out of {total} households ({proportion:.2%}) are cable or fiber."
    else:
        expl = f"Only {len(cable_fiber)} out of {total} households ({proportion:.2%}) are cable or fiber."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one household with household_size 6 and utility_cost of 97.8k."""
    exists = ((df["household_size"] == 6) & (df["utility_cost"] == 97.8)).any()
    if exists:
        expl = "At least one household satisfies the condition."
    else:
        expl = "No household satisfies the condition."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one household with vehicle_count 3 and monthly_income_k of 4.0k."""
    exists = ((df["vehicle_count"] == 3) & (df["monthly_income_k"] == 4.0)).any()
    if exists:
        expl = "At least one household satisfies the condition."
    else:
        expl = "No household satisfies the condition."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. No household with internet_type dsl has utility_cost exceeding 220.5k."""
    dsl = df[df["internet_type"] == "dsl"]
    condition = dsl["utility_cost"] <= 220.5
    truth = condition.all()
    if truth:
        expl = f"All {len(dsl)} dsl households have utility_cost <= 220.5."
    else:
        viol = dsl[~condition]
        expl = f"{len(viol)} dsl households violate the rule (utility_cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a household has rent_k greater than 2.0k, then its internet_type is cable or satellite."""
    high_rent = df[df["rent_k"] > 2.0]
    condition = high_rent["internet_type"].isin(["cable", "satellite"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rent)} households with rent_k > 2.0 have internet_type cable or satellite."
    else:
        viol = high_rent[~condition]
        expl = f"{len(viol)} households with rent_k > 2.0 violate the rule (internet_type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a household has internet_type fiber, then its rent_k is 1.5k or less."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["rent_k"] <= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have rent_k <= 1.5."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (rent_k: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household has household_size 6, then its utility_cost is 97.8k or more."""
    size6 = df[df["household_size"] == 6]
    condition = size6["utility_cost"] >= 97.8
    truth = condition.all()
    if truth:
        expl = f"All {len(size6)} households of size 6 have utility_cost >= 97.8."
    else:
        viol = size6[~condition]
        expl = f"{len(viol)} households of size 6 violate the rule (utility_cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a household has vehicle_count 3, then its monthly_income_k is 9.2k or less."""
    veh3 = df[df["vehicle_count"] == 3]
    condition = veh3["monthly_income_k"] <= 9.2
    truth = condition.all()
    if truth:
        expl = f"All {len(veh3)} households with 3 vehicles have monthly_income_k <= 9.2."
    else:
        viol = veh3[~condition]
        expl = f"{len(viol)} households with 3 vehicles violate the rule (monthly_income_k: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a household has region suburban, then its monthly_income_k is 9.8k or less."""
    sub = df[df["region"] == "suburban"]
    condition = sub["monthly_income_k"] <= 9.8
    truth = condition.all()
    if truth:
        expl = f"All {len(sub)} suburban households have monthly_income_k <= 9.8."
    else:
        viol = sub[~condition]
        expl = f"{len(viol)} suburban households violate the rule (monthly_income_k: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_34.csv")

    # Convert numeric columns
    numeric_cols = ["monthly_income_k", "rent_k", "utility_cost", "household_size", "vehicle_count"]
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
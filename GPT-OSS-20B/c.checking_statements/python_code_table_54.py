import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All suburban households have at least two members."""
    suburban = df[df["region"] == "suburban"]
    if suburban.empty:
        return True, "No suburban households to evaluate."
    condition = suburban["household_size"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(suburban)} suburban households have at least two members."
    else:
        viol = suburban[~condition]
        expl = f"{len(viol)} suburban households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All households with monthly income of 5k or less own three or fewer vehicles."""
    low_income = df[df["monthly_income_k"] <= 5]
    if low_income.empty:
        return True, "No households with income <=5k."
    condition = low_income["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <=5k own <=3 vehicles."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households with income <=5k violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households with monthly income of 5k or less have utility costs below 200k."""
    low_income = df[df["monthly_income_k"] <= 5]
    if low_income.empty:
        return True, "No households with income <=5k."
    condition = low_income["utility_cost"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <=5k have utility costs <200k."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households with income <=5k violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with monthly income of 5k or less pay rent of at least 1.5k."""
    low_income = df[df["monthly_income_k"] <= 5]
    if low_income.empty:
        return True, "No households with income <=5k."
    condition = low_income["rent_k"] >= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <=5k pay rent >=1.5k."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households with income <=5k violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with monthly income of 5k or less pay rent of at most 2.4k."""
    low_income = df[df["monthly_income_k"] <= 5]
    if low_income.empty:
        return True, "No households with income <=5k."
    condition = low_income["rent_k"] <= 2.4
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <=5k pay rent <=2.4k."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households with income <=5k violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with monthly income of 5k or less have household size of five or fewer."""
    low_income = df[df["monthly_income_k"] <= 5]
    if low_income.empty:
        return True, "No households with income <=5k."
    condition = low_income["household_size"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <=5k have household size <=5."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households with income <=5k violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with monthly income of 10k or more own at most three vehicles."""
    high_income = df[df["monthly_income_k"] >= 10]
    if high_income.empty:
        return True, "No households with income >=10k."
    condition = high_income["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >=10k own <=3 vehicles."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households with income >=10k violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income of 10k or more have rent of 2.5k or less."""
    high_income = df[df["monthly_income_k"] >= 10]
    if high_income.empty:
        return True, "No households with income >=10k."
    condition = high_income["rent_k"] <= 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >=10k pay rent <=2.5k."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households with income >=10k violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with monthly income of 10k or more have utility costs below 215k."""
    high_income = df[df["monthly_income_k"] >= 10]
    if high_income.empty:
        return True, "No households with income >=10k."
    condition = high_income["utility_cost"] < 215
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >=10k have utility costs <215k."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households with income >=10k violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with monthly income of 10k or more have household size of six or fewer."""
    high_income = df[df["monthly_income_k"] >= 10]
    if high_income.empty:
        return True, "No households with income >=10k."
    condition = high_income["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >=10k have household size <=6."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households with income >=10k violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with internet type fiber own at most three vehicles."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households."
    condition = fiber["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households own <=3 vehicles."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All fiber households pay rent of 2.5k or less."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households."
    condition = fiber["rent_k"] <= 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households pay rent <=2.5k."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All fiber households have household size of six or fewer."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households."
    condition = fiber["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have household size <=6."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All cable households pay rent of 2.1k or less."""
    cable = df[df["internet_type"] == "cable"]
    if cable.empty:
        return True, "No cable households."
    condition = cable["rent_k"] <= 2.1
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable households pay rent <=2.1k."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All cable households have utility costs below 192k."""
    cable = df[df["internet_type"] == "cable"]
    if cable.empty:
        return True, "No cable households."
    condition = cable["utility_cost"] < 192
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable households have utility costs <192k."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable households violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with rent of 1k or less have utility costs above 150k."""
    low_rent = df[df["rent_k"] <= 1]
    if low_rent.empty:
        return True, "No households with rent <=1k."
    condition = low_rent["utility_cost"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent <=1k have utility costs >150k."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households with rent <=1k violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with rent of 1k or less have monthly income of 8k or more."""
    low_rent = df[df["rent_k"] <= 1]
    if low_rent.empty:
        return True, "No households with rent <=1k."
    condition = low_rent["monthly_income_k"] >= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent <=1k have income >=8k."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households with rent <=1k violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All households with rent of 1k or less have vehicle count of at most 3."""
    low_rent = df[df["rent_k"] <= 1]
    if low_rent.empty:
        return True, "No households with rent <=1k."
    condition = low_rent["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent <=1k have vehicle count <=3."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households with rent <=1k violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with rent of 1k or less have household size of six or fewer."""
    low_rent = df[df["rent_k"] <= 1]
    if low_rent.empty:
        return True, "No households with rent <=1k."
    condition = low_rent["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent <=1k have household size <=6."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households with rent <=1k violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with utility cost over 200k have no vehicles."""
    high_util = df[df["utility_cost"] > 200]
    if high_util.empty:
        return True, "No households with utility cost >200k."
    condition = high_util["vehicle_count"] == 0
    truth = condition.all()
    if truth:
        expl = f"All {len(high_util)} households with utility cost >200k have no vehicles."
    else:
        viol = high_util[~condition]
        expl = f"{len(viol)} households with utility cost >200k violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_54.csv")

    # Convert numeric columns safely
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
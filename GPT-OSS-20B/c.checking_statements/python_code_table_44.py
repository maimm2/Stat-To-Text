import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All rural households have household size no greater than six."""
    rural = df[df["region"] == "rural"]
    condition = rural["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have size <= 6."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All urban households have monthly income not exceeding 7.9 thousand."""
    urban = df[df["region"] == "urban"]
    condition = urban["monthly_income_k"] <= 7.9
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have income <= 7.9."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate the rule (incomes: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All suburban households have at most three vehicles."""
    sub = df[df["region"] == "suburban"]
    condition = sub["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(sub)} suburban households have <= 3 vehicles."
    else:
        viol = sub[~condition]
        expl = f"{len(viol)} suburban households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most households use either fiber or DSL internet."""
    fiber_dsl = df["internet_type"].isin(["fiber", "DSL"])
    proportion = fiber_dsl.mean()
    truth = proportion > 0.5
    expl = f"{proportion*100:.1f}% of households use fiber or DSL."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one household with zero vehicles."""
    truth = (df["vehicle_count"] == 0).any()
    if truth:
        count = df[df["vehicle_count"] == 0].shape[0]
        expl = f"Found {count} household(s) with zero vehicles."
    else:
        expl = "No household has zero vehicles."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one household with utility cost exceeding 200."""
    truth = (df["utility_cost"] > 200).any()
    if truth:
        count = df[df["utility_cost"] > 200].shape[0]
        expl = f"Found {count} household(s) with utility cost > 200."
    else:
        expl = "No household has utility cost > 200."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with monthly income above eight thousand have rent below 2.8 thousand."""
    high_income = df[df["monthly_income_k"] > 8]
    condition = high_income["rent_k"] < 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income > 8 have rent < 2.8."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with utility cost over 150 thousand have at least one vehicle."""
    high_util = df[df["utility_cost"] > 150]
    condition = high_util["vehicle_count"] >= 1
    truth = condition.all()
    if truth:
        expl = f"All {len(high_util)} households with utility cost > 150 have at least one vehicle."
    else:
        viol = high_util[~condition]
        expl = f"{len(viol)} households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with monthly income at most four thousand have rent below 2.8 thousand."""
    low_income = df[df["monthly_income_k"] <= 4]
    condition = low_income["rent_k"] < 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <= 4 have rent < 2.8."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with monthly income at least eight thousand have utility cost above 150 thousand."""
    high_income = df[df["monthly_income_k"] >= 8]
    condition = high_income["utility_cost"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >= 8 have utility cost > 150."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with rent over 2.5 thousand have monthly income not exceeding eight thousand."""
    high_rent = df[df["rent_k"] > 2.5]
    condition = high_rent["monthly_income_k"] <= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rent)} households with rent > 2.5 have income <= 8."
    else:
        viol = high_rent[~condition]
        expl = f"{len(viol)} households violate the rule (incomes: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with household size one use cable internet."""
    size_one = df[df["household_size"] == 1]
    condition = size_one["internet_type"] == "cable"
    truth = condition.all()
    if truth:
        expl = f"All {len(size_one)} households with size 1 use cable internet."
    else:
        viol = size_one[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All rural households have rent not exceeding 2.9 thousand."""
    rural = df[df["region"] == "rural"]
    condition = rural["rent_k"] <= 2.9
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have rent <= 2.9."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All suburban households have rent not exceeding 2.9 thousand."""
    sub = df[df["region"] == "suburban"]
    condition = sub["rent_k"] <= 2.9
    truth = condition.all()
    if truth:
        expl = f"All {len(sub)} suburban households have rent <= 2.9."
    else:
        viol = sub[~condition]
        expl = f"{len(viol)} suburban households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All urban households have rent not exceeding 2.8 thousand."""
    urban = df[df["region"] == "urban"]
    condition = urban["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have rent <= 2.8."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with monthly income between four and five thousand have rent below 2.8 thousand."""
    between = df[(df["monthly_income_k"] >= 4) & (df["monthly_income_k"] <= 5)]
    condition = between["rent_k"] < 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(between)} households with income 4-5 have rent < 2.8."
    else:
        viol = between[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with monthly income above nine thousand have rent not exceeding two thousand."""
    high_income = df[df["monthly_income_k"] > 9]
    condition = high_income["rent_k"] <= 2.0
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income > 9 have rent <= 2.0."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All households with utility cost above 200 thousand use satellite internet."""
    high_util = df[df["utility_cost"] > 200]
    condition = high_util["internet_type"] == "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_util)} households with utility cost > 200 use satellite internet."
    else:
        viol = high_util[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with monthly income at least five thousand have no more than three vehicles."""
    high_income = df[df["monthly_income_k"] >= 5]
    condition = high_income["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income >= 5 have <= 3 vehicles."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with monthly income at most six thousand have rent not exceeding 2.9 thousand."""
    low_income = df[df["monthly_income_k"] <= 6]
    condition = low_income["rent_k"] <= 2.9
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income <= 6 have rent <= 2.9."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_44.csv")

    # Convert numeric columns safely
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
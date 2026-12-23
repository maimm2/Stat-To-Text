import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All rural households have at least four members."""
    rural = df[df["region"] == "rural"]
    condition = rural["household_size"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have at least 4 members."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All urban households have at most three vehicles."""
    urban = df[df["region"] == "urban"]
    condition = urban["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have at most 3 vehicles."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households with monthly income at least 10k have rent at most 2.6k."""
    high_income = df[df["monthly_income_k"] >= 10]
    condition = high_income["rent_k"] <= 2.6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income ≥10k have rent ≤2.6k."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (rents: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with monthly income at least 10k have at most six members."""
    high_income = df[df["monthly_income_k"] >= 10]
    condition = high_income["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income ≥10k have ≤6 members."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with vehicle count of three use satellite or fiber internet."""
    v3 = df[df["vehicle_count"] == 3]
    condition = v3["internet_type"].str.lower().isin(["satellite", "fiber"])
    truth = condition.all()
    if truth:
        expl = f"All {len(v3)} households with 3 vehicles use satellite or fiber."
    else:
        viol = v3[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with vehicle count of two use dsl or fiber internet."""
    v2 = df[df["vehicle_count"] == 2]
    condition = v2["internet_type"].str.lower().isin(["dsl", "fiber"])
    truth = condition.all()
    if truth:
        expl = f"All {len(v2)} households with 2 vehicles use dsl or fiber."
    else:
        viol = v2[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with vehicle count of one use dsl or fiber internet."""
    v1 = df[df["vehicle_count"] == 1]
    condition = v1["internet_type"].str.lower().isin(["dsl", "fiber"])
    truth = condition.all()
    if truth:
        expl = f"All {len(v1)} households with 1 vehicle use dsl or fiber."
    else:
        viol = v1[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with internet type satellite have at most three vehicles."""
    sat = df[df["internet_type"].str.lower() == "satellite"]
    condition = sat["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have ≤3 vehicles."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with internet type fiber have at most three vehicles."""
    fib = df[df["internet_type"].str.lower() == "fiber"]
    condition = fib["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(fib)} fiber households have ≤3 vehicles."
    else:
        viol = fib[~condition]
        expl = f"{len(viol)} fiber households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with internet type cable have at most three vehicles."""
    cab = df[df["internet_type"].str.lower() == "cable"]
    condition = cab["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(cab)} cable households have ≤3 vehicles."
    else:
        viol = cab[~condition]
        expl = f"{len(viol)} cable households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with internet type dsl have at most five members."""
    dsl = df[df["internet_type"].str.lower() == "dsl"]
    condition = dsl["household_size"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(dsl)} dsl households have ≤5 members."
    else:
        viol = dsl[~condition]
        expl = f"{len(viol)} dsl households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with monthly income at most 3.5k have exactly two vehicles."""
    low_income = df[df["monthly_income_k"] <= 3.5]
    condition = low_income["vehicle_count"] == 2
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income ≤3.5k have exactly 2 vehicles."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a household's rent exceeds 2.5k, then its utility cost is at least 107k."""
    high_rent = df[df["rent_k"] > 2.5]
    condition = high_rent["utility_cost"] >= 107
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rent)} households with rent >2.5k have utility cost ≥107k."
    else:
        viol = high_rent[~condition]
        expl = f"{len(viol)} households violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households with rent at most 1.2k have utility cost at most 170k."""
    low_rent = df[df["rent_k"] <= 1.2]
    condition = low_rent["utility_cost"] <= 170
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent ≤1.2k have utility cost ≤170k."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with rent at most 1.2k have at most six members."""
    low_rent = df[df["rent_k"] <= 1.2]
    condition = low_rent["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent ≤1.2k have ≤6 members."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households violate the rule (sizes: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with rent at most 1.2k have internet type satellite or cable."""
    low_rent = df[df["rent_k"] <= 1.2]
    condition = low_rent["internet_type"].str.lower().isin(["satellite", "cable"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent ≤1.2k use satellite or cable."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with rent at most 1.2k have at most three vehicles."""
    low_rent = df[df["rent_k"] <= 1.2]
    condition = low_rent["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} households with rent ≤1.2k have ≤3 vehicles."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most households have rent at most 2.6k."""
    proportion = (df["rent_k"] <= 2.6).mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of households have rent ≤2.6k."
    else:
        expl = f"Only {proportion*100:.1f}% of households have rent ≤2.6k."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No household has more than three vehicles."""
    condition = df["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All households have ≤3 vehicles."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household with monthly income exceeding 11k."""
    truth = (df["monthly_income_k"] > 11).any()
    if truth:
        count = df[df["monthly_income_k"] > 11].shape[0]
        expl = f"{count} household(s) have income >11k."
    else:
        expl = "No household has income >11k."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_14.csv")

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
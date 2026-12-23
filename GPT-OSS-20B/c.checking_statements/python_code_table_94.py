import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All rural households have household size at most 6."""
    rural = df[df["region"] == "rural"]
    condition = rural["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have size <= 6."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All urban households have household size at most 6."""
    urban = df[df["region"] == "urban"]
    condition = urban["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have size <= 6."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All suburban households have household size at most 6."""
    suburban = df[df["region"] == "suburban"]
    condition = suburban["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(suburban)} suburban households have size <= 6."
    else:
        viol = suburban[~condition]
        expl = f"{len(viol)} suburban households violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with no vehicles have monthly income at least 4.5k."""
    no_vehicles = df[df["vehicle_count"] == 0]
    condition = no_vehicles["monthly_income_k"] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(no_vehicles)} households with no vehicles have income >= 4.5k."
    else:
        viol = no_vehicles[~condition]
        expl = f"{len(viol)} households with no vehicles have income < 4.5k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with rent greater than 2.5k have at most one vehicle."""
    rent_gt = df[df["rent_k"] > 2.5]
    condition = rent_gt["vehicle_count"] <= 1
    truth = condition.all()
    if truth:
        expl = f"All {len(rent_gt)} households with rent > 2.5k have <= 1 vehicle."
    else:
        viol = rent_gt[~condition]
        expl = f"{len(viol)} households with rent > 2.5k have > 1 vehicle."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Satellite internet is the most common type among households."""
    counts = df["internet_type"].value_counts()
    satellite_count = counts.get("satellite", 0)
    max_count = counts.max()
    truth = satellite_count == max_count and satellite_count > counts.drop("satellite", errors="ignore").max()
    if truth:
        expl = f"Satellite is the most common with {satellite_count} households."
    else:
        most_common = counts.idxmax()
        expl = f"Satellite has {satellite_count} households; {most_common} has {max_count} households."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with utility cost over 200k have at least three vehicles."""
    over_200 = df[df["utility_cost"] > 200]
    condition = over_200["vehicle_count"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(over_200)} households with utility cost > 200k have >= 3 vehicles."
    else:
        viol = over_200[~condition]
        expl = f"{len(viol)} households with utility cost > 200k have < 3 vehicles."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income below 5k have rent at most 2.2k."""
    below_5 = df[df["monthly_income_k"] < 5]
    condition = below_5["rent_k"] <= 2.2
    truth = condition.all()
    if truth:
        expl = f"All {len(below_5)} households with income < 5k have rent <= 2.2k."
    else:
        viol = below_5[~condition]
        expl = f"{len(viol)} households with income < 5k have rent > 2.2k."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with monthly income above 9k have rent at most 2.8k."""
    above_9 = df[df["monthly_income_k"] > 9]
    condition = above_9["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(above_9)} households with income > 9k have rent <= 2.8k."
    else:
        viol = above_9[~condition]
        expl = f"{len(viol)} households with income > 9k have rent > 2.8k."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with monthly income above 10k have vehicle count zero."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["vehicle_count"] == 0
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k have 0 vehicles."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k have vehicle count > 0."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with monthly income above 10k have internet type satellite."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["internet_type"] == "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k use satellite internet."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k do not use satellite internet."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with monthly income above 10k have region rural."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["region"] == "rural"
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k are in rural region."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k are not in rural region."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All households with monthly income above 10k have utility cost at most 136.8k."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["utility_cost"] <= 136.8
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k have utility cost <= 136.8k."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k have utility cost > 136.8k."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households with monthly income above 10k have rent at most 2.1k."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["rent_k"] <= 2.1
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k have rent <= 2.1k."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k have rent > 2.1k."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with monthly income above 10k have household size 5."""
    above_10 = df[df["monthly_income_k"] > 10]
    condition = above_10["household_size"] == 5
    truth = condition.all()
    if truth:
        expl = f"All {len(above_10)} households with income > 10k have household size 5."
    else:
        viol = above_10[~condition]
        expl = f"{len(viol)} households with income > 10k have household size != 5."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All suburban households have monthly income between 6.2k and 9.3k."""
    suburban = df[df["region"] == "suburban"]
    condition = suburban["monthly_income_k"].between(6.2, 9.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(suburban)} suburban households have income between 6.2k and 9.3k."
    else:
        viol = suburban[~condition]
        expl = f"{len(viol)} suburban households have income outside 6.2k-9.3k."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with internet type fiber have vehicle count at most 3."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have <= 3 vehicles."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households have > 3 vehicles."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All households with internet type satellite have vehicle count at most 3."""
    satellite = df[df["internet_type"] == "satellite"]
    condition = satellite["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(satellite)} satellite households have <= 3 vehicles."
    else:
        viol = satellite[~condition]
        expl = f"{len(viol)} satellite households have > 3 vehicles."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with internet type cable have vehicle count at most 3."""
    cable = df[df["internet_type"] == "cable"]
    condition = cable["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable households have <= 3 vehicles."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable households have > 3 vehicles."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with utility cost over 150k have internet type other than DSL."""
    over_150 = df[df["utility_cost"] > 150]
    condition = over_150["internet_type"] != "dsl"
    truth = condition.all()
    if truth:
        expl = f"All {len(over_150)} households with utility cost > 150k use non-DSL internet."
    else:
        viol = over_150[~condition]
        expl = f"{len(viol)} households with utility cost > 150k use DSL internet."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_94.csv")

    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["region"] = df["region"].str.lower()
    df["internet_type"] = df["internet_type"].str.lower()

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
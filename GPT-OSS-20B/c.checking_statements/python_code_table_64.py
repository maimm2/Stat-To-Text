import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with satellite internet have at least one vehicle."""
    sat = df[df["internet_type"] == "satellite"]
    if sat.empty:
        return True, "No satellite households to evaluate."
    cond = sat["vehicle_count"] >= 1
    truth = cond.all()
    if truth:
        expl = f"All {len(sat)} satellite households have at least one vehicle."
    else:
        viol = sat[~cond]
        expl = f"{len(viol)} satellite households violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All households with fiber internet have rent less than 2.5."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households to evaluate."
    cond = fiber["rent_k"] < 2.5
    truth = cond.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have rent less than 2.5."
    else:
        viol = fiber[~cond]
        expl = f"{len(viol)} fiber households violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households with fiber internet have utility cost greater than 80."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households to evaluate."
    cond = fiber["utility_cost"] > 80
    truth = cond.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have utility cost greater than 80."
    else:
        viol = fiber[~cond]
        expl = f"{len(viol)} fiber households violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with monthly income greater than 8 have rent less than 3."""
    inc_gt8 = df[df["monthly_income_k"] > 8]
    if inc_gt8.empty:
        return True, "No households with income > 8 to evaluate."
    cond = inc_gt8["rent_k"] < 3
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_gt8)} households with income > 8 have rent less than 3."
    else:
        viol = inc_gt8[~cond]
        expl = f"{len(viol)} households with income > 8 violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with monthly income greater than 8 have utility cost less than 200."""
    inc_gt8 = df[df["monthly_income_k"] > 8]
    if inc_gt8.empty:
        return True, "No households with income > 8 to evaluate."
    cond = inc_gt8["utility_cost"] < 200
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_gt8)} households with income > 8 have utility cost less than 200."
    else:
        viol = inc_gt8[~cond]
        expl = f"{len(viol)} households with income > 8 violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with monthly income greater than 8 have rent greater than 1."""
    inc_gt8 = df[df["monthly_income_k"] > 8]
    if inc_gt8.empty:
        return True, "No households with income > 8 to evaluate."
    cond = inc_gt8["rent_k"] > 1
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_gt8)} households with income > 8 have rent greater than 1."
    else:
        viol = inc_gt8[~cond]
        expl = f"{len(viol)} households with income > 8 violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with monthly income greater than 8 have region urban or rural."""
    inc_gt8 = df[df["monthly_income_k"] > 8]
    if inc_gt8.empty:
        return True, "No households with income > 8 to evaluate."
    cond = inc_gt8["region"].isin(["urban", "rural"])
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_gt8)} households with income > 8 have region urban or rural."
    else:
        viol = inc_gt8[~cond]
        expl = f"{len(viol)} households with income > 8 violate the rule (regions: {', '.join(map(str, viol['region'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income less than 5 have utility cost greater than 80."""
    inc_lt5 = df[df["monthly_income_k"] < 5]
    if inc_lt5.empty:
        return True, "No households with income < 5 to evaluate."
    cond = inc_lt5["utility_cost"] > 80
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_lt5)} households with income < 5 have utility cost greater than 80."
    else:
        viol = inc_lt5[~cond]
        expl = f"{len(viol)} households with income < 5 violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with monthly income less than 5 have vehicle count 0 or 2."""
    inc_lt5 = df[df["monthly_income_k"] < 5]
    if inc_lt5.empty:
        return True, "No households with income < 5 to evaluate."
    cond = inc_lt5["vehicle_count"].isin([0, 2])
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_lt5)} households with income < 5 have vehicle count 0 or 2."
    else:
        viol = inc_lt5[~cond]
        expl = f"{len(viol)} households with income < 5 violate the rule (vehicle counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with monthly income less than 5 have rent at most 2.0."""
    inc_lt5 = df[df["monthly_income_k"] < 5]
    if inc_lt5.empty:
        return True, "No households with income < 5 to evaluate."
    cond = inc_lt5["rent_k"] <= 2.0
    truth = cond.all()
    if truth:
        expl = f"All {len(inc_lt5)} households with income < 5 have rent at most 2.0."
    else:
        viol = inc_lt5[~cond]
        expl = f"{len(viol)} households with income < 5 violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with vehicle count 0 have internet type cable or fiber."""
    v0 = df[df["vehicle_count"] == 0]
    if v0.empty:
        return True, "No households with 0 vehicles to evaluate."
    cond = v0["internet_type"].isin(["cable", "fiber"])
    truth = cond.all()
    if truth:
        expl = f"All {len(v0)} households with 0 vehicles have internet type cable or fiber."
    else:
        viol = v0[~cond]
        expl = f"{len(viol)} households with 0 vehicles violate the rule (internet types: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with vehicle count 0 have rent at most 2.0."""
    v0 = df[df["vehicle_count"] == 0]
    if v0.empty:
        return True, "No households with 0 vehicles to evaluate."
    cond = v0["rent_k"] <= 2.0
    truth = cond.all()
    if truth:
        expl = f"All {len(v0)} households with 0 vehicles have rent at most 2.0."
    else:
        viol = v0[~cond]
        expl = f"{len(viol)} households with 0 vehicles violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All households with vehicle count 0 have utility cost greater than 80."""
    v0 = df[df["vehicle_count"] == 0]
    if v0.empty:
        return True, "No households with 0 vehicles to evaluate."
    cond = v0["utility_cost"] > 80
    truth = cond.all()
    if truth:
        expl = f"All {len(v0)} households with 0 vehicles have utility cost greater than 80."
    else:
        viol = v0[~cond]
        expl = f"{len(viol)} households with 0 vehicles violate the rule (utility costs: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households with vehicle count 1 have monthly income between 5.8 and 8.6."""
    v1 = df[df["vehicle_count"] == 1]
    if v1.empty:
        return True, "No households with 1 vehicle to evaluate."
    cond = v1["monthly_income_k"].between(5.8, 8.6, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(v1)} households with 1 vehicle have monthly income between 5.8 and 8.6."
    else:
        viol = v1[~cond]
        expl = f"{len(viol)} households with 1 vehicle violate the rule (monthly incomes: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with vehicle count 1 have rent less than 2.0."""
    v1 = df[df["vehicle_count"] == 1]
    if v1.empty:
        return True, "No households with 1 vehicle to evaluate."
    cond = v1["rent_k"] < 2.0
    truth = cond.all()
    if truth:
        expl = f"All {len(v1)} households with 1 vehicle have rent less than 2.0."
    else:
        viol = v1[~cond]
        expl = f"{len(viol)} households with 1 vehicle violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with vehicle count 2 have monthly income between 3.9 and 6.3."""
    v2 = df[df["vehicle_count"] == 2]
    if v2.empty:
        return True, "No households with 2 vehicles to evaluate."
    cond = v2["monthly_income_k"].between(3.9, 6.3, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(v2)} households with 2 vehicles have monthly income between 3.9 and 6.3."
    else:
        viol = v2[~cond]
        expl = f"{len(viol)} households with 2 vehicles violate the rule (monthly incomes: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with vehicle count 2 have rent less than 2.0."""
    v2 = df[df["vehicle_count"] == 2]
    if v2.empty:
        return True, "No households with 2 vehicles to evaluate."
    cond = v2["rent_k"] < 2.0
    truth = cond.all()
    if truth:
        expl = f"All {len(v2)} households with 2 vehicles have rent less than 2.0."
    else:
        viol = v2[~cond]
        expl = f"{len(viol)} households with 2 vehicles violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All households with vehicle count 3 have monthly income greater than 5."""
    v3 = df[df["vehicle_count"] == 3]
    if v3.empty:
        return True, "No households with 3 vehicles to evaluate."
    cond = v3["monthly_income_k"] > 5
    truth = cond.all()
    if truth:
        expl = f"All {len(v3)} households with 3 vehicles have monthly income greater than 5."
    else:
        viol = v3[~cond]
        expl = f"{len(viol)} households with 3 vehicles violate the rule (monthly incomes: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with vehicle count 3 have rent less than 3."""
    v3 = df[df["vehicle_count"] == 3]
    if v3.empty:
        return True, "No households with 3 vehicles to evaluate."
    cond = v3["rent_k"] < 3
    truth = cond.all()
    if truth:
        expl = f"All {len(v3)} households with 3 vehicles have rent less than 3."
    else:
        viol = v3[~cond]
        expl = f"{len(viol)} households with 3 vehicles violate the rule (rent values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most households have fewer than three vehicles."""
    total = len(df)
    if total == 0:
        return True, "No households to evaluate."
    proportion = (df["vehicle_count"] < 3).mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of households have fewer than three vehicles."
    else:
        expl = f"Only {proportion*100:.1f}% of households have fewer than three vehicles."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_64.csv")

    # Convert numeric columns
    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    # Ensure vehicle_count is integer where possible
    df["vehicle_count"] = df["vehicle_count"].astype('Int64')

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
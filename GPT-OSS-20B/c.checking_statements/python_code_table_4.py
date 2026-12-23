import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with satellite internet pay rent of at most 2.7k."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have rent <= 2.7k."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All households with monthly income less than 5k have utility cost over 100."""
    low_inc = df[df["monthly_income_k"] < 5]
    condition = low_inc["utility_cost"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(low_inc)} households with income < 5k have utility cost > 100."
    else:
        viol = low_inc[~condition]
        expl = f"{len(viol)} households with income < 5k violate the rule (utility cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households earning more than 8k monthly pay rent of at most 2.7k."""
    high_inc = df[df["monthly_income_k"] > 8]
    condition = high_inc["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 8k have rent <= 2.7k."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 8k violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with fiber internet have exactly four members."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["household_size"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have exactly 4 members."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (size: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with DSL internet have at most five members."""
    dsl = df[df["internet_type"] == "DSL"]
    condition = dsl["household_size"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(dsl)} DSL households have <= 5 members."
    else:
        viol = dsl[~condition]
        expl = f"{len(viol)} DSL households violate the rule (size: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with monthly income greater than 10k have at most six members."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have <= 6 members."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (size: {', '.join(map(str, viol['household_size'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households with monthly income greater than 10k have utility cost at most 213.8."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["utility_cost"] <= 213.8
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have utility cost <= 213.8."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (utility cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income greater than 10k have internet type either DSL or satellite."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["internet_type"].isin(["DSL", "satellite"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have internet type DSL or satellite."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (internet type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with monthly income greater than 10k have at most two vehicles."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["vehicle_count"] <= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have <= 2 vehicles."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (vehicles: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with monthly income greater than 10k have rent of at most 2.7k."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have rent <= 2.7k."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with monthly income greater than 10k have utility cost over 95."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["utility_cost"] > 95
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have utility cost > 95."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (utility cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with monthly income greater than 10k have internet type not cable."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["internet_type"] != "cable"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have internet type not cable."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (internet type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All households with monthly income greater than 10k have internet type not fiber."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["internet_type"] != "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_inc)} households with income > 10k have internet type not fiber."
    else:
        viol = high_inc[~condition]
        expl = f"{len(viol)} households with income > 10k violate the rule (internet type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All urban households have at most one vehicle."""
    urban = df[df["region"] == "urban"]
    condition = urban["vehicle_count"] <= 1
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have <= 1 vehicle."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate the rule (vehicles: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with no vehicles pay rent of at most 2.7k."""
    no_veh = df[df["vehicle_count"] == 0]
    condition = no_veh["rent_k"] <= 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(no_veh)} households with 0 vehicles have rent <= 2.7k."
    else:
        viol = no_veh[~condition]
        expl = f"{len(viol)} households with 0 vehicles violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with two vehicles have internet type not fiber."""
    two_veh = df[df["vehicle_count"] == 2]
    condition = two_veh["internet_type"] != "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(two_veh)} households with 2 vehicles have internet type not fiber."
    else:
        viol = two_veh[~condition]
        expl = f"{len(viol)} households with 2 vehicles violate the rule (internet type: {', '.join(map(str, viol['internet_type'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All households with two vehicles earn more than 3k monthly."""
    two_veh = df[df["vehicle_count"] == 2]
    condition = two_veh["monthly_income_k"] > 3
    truth = condition.all()
    if truth:
        expl = f"All {len(two_veh)} households with 2 vehicles have income > 3k."
    else:
        viol = two_veh[~condition]
        expl = f"{len(viol)} households with 2 vehicles violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one household with internet type fiber."""
    exists = df["internet_type"].eq("fiber").any()
    if exists:
        expl = "At least one household has internet type fiber."
    else:
        expl = "No household has internet type fiber."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one household with household size 6."""
    exists = (df["household_size"] == 6).any()
    if exists:
        expl = "At least one household has size 6."
    else:
        expl = "No household has size 6."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household with monthly income greater than 10k and internet type satellite."""
    exists = ((df["monthly_income_k"] > 10) & (df["internet_type"] == "satellite")).any()
    if exists:
        expl = "At least one household has income > 10k and internet type satellite."
    else:
        expl = "No household has income > 10k with internet type satellite."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_4.csv")

    # Convert numeric columns safely
    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Standardize internet_type to lowercase for consistency
    df["internet_type"] = df["internet_type"].str.lower()
    df["region"] = df["region"].str.lower()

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
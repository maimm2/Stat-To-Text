import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All suburban households have rent_k of at least 0.8 thousand dollars."""
    sub = df[df["region"] == "suburban"]
    condition = sub["rent_k"] >= 0.8
    truth = condition.all()
    if truth:
        expl = f"All {len(sub)} suburban households have rent_k ≥ 0.8."
    else:
        viol = sub[~condition]
        expl = f"{len(viol)} suburban households violate (rent_k min: {viol['rent_k'].min()}, max: {viol['rent_k'].max()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All rural households use satellite internet."""
    rural = df[df["region"] == "rural"]
    condition = rural["internet_type"] == "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households use satellite."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households do not use satellite (types: {', '.join(viol['internet_type'].unique())})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households with fiber internet have rent_k no greater than 2.2 thousand dollars."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["rent_k"] <= 2.2
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have rent_k ≤ 2.2."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate (rent_k max: {viol['rent_k'].max()}, min: {viol['rent_k'].min()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with monthly_income_k of 9.0 thousand dollars or more have rent_k of at least 2.0 thousand dollars."""
    high_income = df[df["monthly_income_k"] >= 9.0]
    condition = high_income["rent_k"] >= 2.0
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} high‑income households have rent_k ≥ 2.0."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} high‑income households violate (rent_k min: {viol['rent_k'].min()}, max: {viol['rent_k'].max()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one urban household that owns zero vehicles."""
    cond = df[(df["region"] == "urban") & (df["vehicle_count"] == 0)]
    truth = len(cond) > 0
    expl = f"Found {len(cond)} matching household(s)." if truth else "No urban household with zero vehicles found."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one suburban household with a utility cost below 90 thousand dollars."""
    cond = df[(df["region"] == "suburban") & (df["utility_cost"] < 90)]
    truth = len(cond) > 0
    expl = f"Found {len(cond)} matching household(s)." if truth else "No suburban household with utility_cost < 90 found."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one household with exactly three vehicles."""
    cond = df[df["vehicle_count"] == 3]
    truth = len(cond) > 0
    expl = f"Found {len(cond)} household(s) with three vehicles." if truth else "No household with three vehicles found."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one household with DSL internet and rent_k greater than 2.0 thousand dollars."""
    cond = df[(df["internet_type"] == "DSL") & (df["rent_k"] > 2.0)]
    truth = len(cond) > 0
    expl = f"Found {len(cond)} matching household(s)." if truth else "No DSL household with rent_k > 2.0 found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one household where the utility cost exceeds 200 thousand dollars."""
    cond = df[df["utility_cost"] > 200]
    truth = len(cond) > 0
    expl = f"Found {len(cond)} household(s) with utility_cost > 200." if truth else "No household exceeds utility_cost of 200."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most households (more than half) have either fiber or DSL internet."""
    total = len(df)
    have = df[df["internet_type"].isin(["fiber", "DSL"])]
    truth = len(have) > total / 2
    expl = f"{len(have)} out of {total} households have fiber/DSL ({len(have)/total:.1%})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most households have at least one vehicle."""
    total = len(df)
    have = df[df["vehicle_count"] >= 1]
    truth = len(have) > total / 2
    expl = f"{len(have)} out of {total} households have ≥1 vehicle ({len(have)/total:.1%})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most suburban households have rent_k above 1.5 thousand dollars."""
    sub = df[df["region"] == "suburban"]
    total = len(sub)
    have = sub[sub["rent_k"] > 1.5]
    truth = total > 0 and len(have) > total / 2
    if total == 0:
        expl = "No suburban households in data."
    else:
        expl = f"{len(have)} out of {total} suburban households have rent_k > 1.5 ({len(have)/total:.1%})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a household is urban, then its utility cost is at least 84.4 thousand dollars."""
    urban = df[df["region"] == "urban"]
    condition = urban["utility_cost"] >= 84.4
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have utility_cost ≥ 84.4."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households violate (min utility_cost: {viol['utility_cost'].min()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a household has two vehicles, then its internet type is not fiber."""
    two_veh = df[df["vehicle_count"] == 2]
    condition = two_veh["internet_type"] != "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(two_veh)} households with two vehicles do not use fiber."
    else:
        viol = two_veh[~condition]
        expl = f"{len(viol)} households with two vehicles use fiber."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a household's rent_k is below 1.0 thousand dollars, then its internet type is fiber."""
    low_rent = df[df["rent_k"] < 1.0]
    condition = low_rent["internet_type"] == "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} low‑rent households use fiber."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} low‑rent households do not use fiber (types: {', '.join(viol['internet_type'].unique())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a household's monthly_income_k is below 5.0 thousand dollars, then the household is located in either the urban or rural region."""
    low_income = df[df["monthly_income_k"] < 5.0]
    condition = low_income["region"].isin(["urban", "rural"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} low‑income households are urban or rural."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} low‑income households are in region(s): {', '.join(viol['region'].unique())}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No suburban household has zero vehicles."""
    sub = df[df["region"] == "suburban"]
    condition = sub["vehicle_count"] != 0
    truth = condition.all()
    if truth:
        expl = f"All {len(sub)} suburban households have at least one vehicle."
    else:
        viol = sub[sub["vehicle_count"] == 0]
        expl = f"{len(viol)} suburban households have zero vehicles."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No rural household uses cable internet."""
    rural = df[df["region"] == "rural"]
    condition = rural["internet_type"] != "cable"
    truth = condition.all()
    if truth:
        expl = f"No rural household uses cable."
    else:
        viol = rural[rural["internet_type"] == "cable"]
        expl = f"{len(viol)} rural households use cable."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No household with three vehicles uses fiber internet."""
    three = df[df["vehicle_count"] == 3]
    condition = three["internet_type"] != "fiber"
    truth = condition.all()
    if truth:
        expl = f"No three‑vehicle household uses fiber."
    else:
        viol = three[three["internet_type"] == "fiber"]
        expl = f"{len(viol)} three‑vehicle households use fiber."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with satellite internet have a utility cost of at least 127 thousand dollars."""
    sat = df[df["internet_type"] == "satellite"]
    condition = sat["utility_cost"] >= 127
    truth = condition.all()
    if truth:
        expl = f"All {len(sat)} satellite households have utility_cost ≥ 127."
    else:
        viol = sat[~condition]
        expl = f"{len(viol)} satellite households violate (min utility_cost: {viol['utility_cost'].min()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_24.csv")
    # Convert numeric columns safely
    for col in ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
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
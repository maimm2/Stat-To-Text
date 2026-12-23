import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. Exactly one suburban household uses fiber internet."""
    cnt = df[(df["region"] == "suburban") & (df["internet_type"] == "fiber")].shape[0]
    truth = cnt == 1
    expl = f"Found {cnt} suburban household(s) with fiber internet."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. The household with the highest monthly income (11.1k) is a suburban household of size 1."""
    max_income = df["monthly_income_k"].max()
    rows = df[df["monthly_income_k"] == max_income]
    truth = (abs(max_income - 11.1) < 1e-6) and (rows["region"] == "suburban").all() and (rows["household_size"] == 1).all()
    if truth:
        expl = f"Highest income is {max_income}k, belongs to suburban household(s) of size 1."
    else:
        expl = f"Highest income is {max_income}k; condition not met (region/size mismatch or value differs)."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All households with zero vehicles are located in either suburban or rural regions."""
    zero_veh = df[df["vehicle_count"] == 0]
    condition = zero_veh["region"].isin(["suburban", "rural"]).all()
    truth = condition
    if truth:
        expl = f"All {len(zero_veh)} zero‑vehicle households are in suburban or rural."
    else:
        bad = zero_veh[~zero_veh["region"].isin(["suburban", "rural"])]
        expl = f"{len(bad)} zero‑vehicle household(s) located in {bad['region'].unique().tolist()}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. More than half of the households use either satellite or cable internet."""
    cnt = df[df["internet_type"].isin(["satellite", "cable"])].shape[0]
    truth = cnt > len(df) / 2
    expl = f"{cnt} out of {len(df)} households use satellite or cable."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No urban household has a vehicle count of 2."""
    bad = df[(df["region"] == "urban") & (df["vehicle_count"] == 2)]
    truth = bad.empty
    expl = f"{len(bad)} urban household(s) have 2 vehicles." if not truth else "No urban household has 2 vehicles."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Households with satellite internet have a higher average utility cost than those with DSL."""
    sat_mean = df[df["internet_type"] == "satellite"]["utility_cost"].mean()
    dsl_mean = df[df["internet_type"] == "DSL"]["utility_cost"].mean()
    truth = sat_mean > dsl_mean
    expl = f"Satellite avg utility = {sat_mean:.2f}, DSL avg utility = {dsl_mean:.2f}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The household with the lowest utility cost (95.6) is a suburban household with DSL internet and monthly income 8.6k."""
    min_cost = df["utility_cost"].min()
    rows = df[df["utility_cost"] == min_cost]
    truth = (abs(min_cost - 95.6) < 1e-6) and (rows["region"] == "suburban").all() and (rows["internet_type"] == "DSL").all() and (abs(rows["monthly_income_k"] - 8.6) < 1e-6).all()
    if truth:
        expl = f"Lowest cost {min_cost} matches the described household."
    else:
        expl = f"Lowest cost is {min_cost}; does not meet all described attributes."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income above 10k are located in urban or suburban regions."""
    high_inc = df[df["monthly_income_k"] > 10]
    condition = high_inc["region"].isin(["urban", "suburban"]).all()
    truth = condition
    if truth:
        expl = f"All {len(high_inc)} high‑income households are urban/suburban."
    else:
        bad = high_inc[~high_inc["region"].isin(["urban", "suburban"])]
        expl = f"{len(bad)} high‑income household(s) located in {bad['region'].unique().tolist()}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The majority of households have a size of three or more members."""
    cnt = df[df["household_size"] >= 3].shape[0]
    truth = cnt > len(df) / 2
    expl = f"{cnt} out of {len(df)} households have size >=3."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one household with both a vehicle count of 2 and cable internet."""
    exists = not df[(df["vehicle_count"] == 2) & (df["internet_type"] == "cable")].empty
    truth = exists
    expl = "At least one such household exists." if exists else "No household meets both conditions."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No household with fiber internet has more than one vehicle."""
    fiber = df[df["internet_type"] == "fiber"]
    bad = fiber[fiber["vehicle_count"] > 1]
    truth = bad.empty
    expl = f"{len(bad)} fiber household(s) have >1 vehicle." if not truth else "All fiber households have ≤1 vehicle."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with monthly income exceeding 11k have rent of at least 1.8k."""
    high_inc = df[df["monthly_income_k"] > 11]
    condition = (high_inc["rent_k"] >= 1.8).all()
    truth = condition
    if truth:
        expl = f"All {len(high_inc)} households meet the rent threshold."
    else:
        bad = high_inc[high_inc["rent_k"] < 1.8]
        expl = f"{len(bad)} household(s) have rent below 1.8k."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Across all households, there are 17 vehicles in total."""
    total = df["vehicle_count"].sum()
    truth = total == 17
    expl = f"Total vehicles = {total}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The average monthly income across the 15 households is about 7.0k."""
    avg = df["monthly_income_k"].mean()
    truth = abs(avg - 7.0) <= 0.1
    expl = f"Average income = {avg:.2f}k (target ~7.0k)."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The household with the highest utility cost (217.9) is an urban household with DSL internet and monthly income 9.2k."""
    max_cost = df["utility_cost"].max()
    rows = df[df["utility_cost"] == max_cost]
    truth = (abs(max_cost - 217.9) < 1e-6) and (rows["region"] == "urban").all() and (rows["internet_type"] == "DSL").all() and (abs(rows["monthly_income_k"] - 9.2) < 1e-6).all()
    if truth:
        expl = f"Highest cost {max_cost} matches the described household."
    else:
        expl = f"Highest cost is {max_cost}; does not satisfy all described attributes."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All suburban households have rent between 0.8k and 2.7k."""
    sub = df[df["region"] == "suburban"]
    condition = sub["rent_k"].between(0.8, 2.7, inclusive="both").all()
    truth = condition
    if truth:
        expl = f"All {len(sub)} suburban households have rent within [0.8, 2.7]k."
    else:
        bad = sub[~sub["rent_k"].between(0.8, 2.7, inclusive="both")]
        expl = f"{len(bad)} suburban household(s) have rent outside the range."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No household with zero vehicles has utility cost above 200."""
    zero = df[df["vehicle_count"] == 0]
    condition = (zero["utility_cost"] <= 200).all()
    truth = condition
    if truth:
        expl = f"All {len(zero)} zero‑vehicle households have utility ≤200."
    else:
        bad = zero[zero["utility_cost"] > 200]
        expl = f"{len(bad)} zero‑vehicle household(s) have utility >200."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The only household with internet type fiber is a suburban household with size 4 and vehicle count 1."""
    fiber = df[df["internet_type"] == "fiber"]
    cnt = fiber.shape[0]
    condition = (cnt == 1) and (fiber["region"].iloc[0] == "suburban") and (fiber["household_size"].iloc[0] == 4) and (fiber["vehicle_count"].iloc[0] == 1)
    truth = condition
    if truth:
        expl = "Exactly one fiber household matches the described attributes."
    else:
        expl = f"Fiber households count = {cnt}; attributes mismatch."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Rural households have an average vehicle count of about 1.3 per household."""
    rural = df[df["region"] == "rural"]
    avg = rural["vehicle_count"].mean()
    truth = abs(avg - 1.3) <= 0.1
    expl = f"Rural average vehicle count = {avg:.2f} (target ~1.3)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most households (12 out of 15) have rent of at least 1.4k."""
    cnt = df[df["rent_k"] >= 1.4].shape[0]
    truth = cnt == 12
    expl = f"{cnt} households have rent ≥1.4k."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_4.csv")
    # Convert numeric columns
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
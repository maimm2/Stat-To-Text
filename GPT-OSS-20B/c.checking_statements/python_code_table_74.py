import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with monthly income greater than 9.0 k have rent less than 2.5 k."""
    high_income = df[df["monthly_income_k"] > 9.0]
    if high_income.empty:
        return True, "No households have monthly income > 9.0 k, so the statement holds vacuously."
    condition = high_income["rent_k"] < 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(high_income)} households with income > 9.0 k have rent < 2.5 k."
    else:
        viol = high_income[~condition]
        expl = f"{len(viol)} households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. Most households use fiber or cable internet."""
    fiber_cable = df[df["internet_type"].isin(["fiber", "cable"])]
    proportion = len(fiber_cable) / len(df)
    truth = proportion > 0.5
    if truth:
        expl = f"{len(fiber_cable)} out of {len(df)} households ({proportion:.2%}) use fiber or cable."
    else:
        expl = f"Only {len(fiber_cable)} out of {len(df)} households ({proportion:.2%}) use fiber or cable."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one household with utility cost exceeding 200.0."""
    exists = (df["utility_cost"] > 200.0).any()
    if exists:
        count = df[df["utility_cost"] > 200.0].shape[0]
        expl = f"{count} household(s) have utility cost > 200.0."
    else:
        expl = "No household has utility cost > 200.0."
    return exists, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with household size 6 have monthly income at least 4.3 k."""
    size6 = df[df["household_size"] == 6]
    if size6.empty:
        return True, "No households have size 6, so the statement holds vacuously."
    condition = size6["monthly_income_k"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(size6)} households with size 6 have income >= 4.3 k."
    else:
        viol = size6[~condition]
        expl = f"{len(viol)} households violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one suburban household with rent below 2.0 k."""
    exists = ((df["region"] == "suburban") & (df["rent_k"] < 2.0)).any()
    if exists:
        count = df[(df["region"] == "suburban") & (df["rent_k"] < 2.0)].shape[0]
        expl = f"{count} suburban household(s) have rent < 2.0 k."
    else:
        expl = "No suburban household has rent < 2.0 k."
    return exists, expl

def stmt_6(df: pd.DataFrame):
    """6. All satellite households have at most three vehicles."""
    satellite = df[df["internet_type"] == "satellite"]
    if satellite.empty:
        return True, "No satellite households, so the statement holds vacuously."
    condition = satellite["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(satellite)} satellite households have <= 3 vehicles."
    else:
        viol = satellite[~condition]
        expl = f"{len(viol)} satellite households violate the rule (vehicles: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most households have monthly income between 4.0 and 10.0 k."""
    between = df[(df["monthly_income_k"] >= 4.0) & (df["monthly_income_k"] <= 10.0)]
    proportion = len(between) / len(df)
    truth = proportion > 0.5
    if truth:
        expl = f"{len(between)} out of {len(df)} households ({proportion:.2%}) have income between 4.0 and 10.0 k."
    else:
        expl = f"Only {len(between)} out of {len(df)} households ({proportion:.2%}) have income between 4.0 and 10.0 k."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one household with rent exactly 0.8 k."""
    exists = (df["rent_k"] == 0.8).any()
    if exists:
        count = df[df["rent_k"] == 0.8].shape[0]
        expl = f"{count} household(s) have rent exactly 0.8 k."
    else:
        expl = "No household has rent exactly 0.8 k."
    return exists, expl

def stmt_9(df: pd.DataFrame):
    """9. All fiber households have monthly income no more than 10.9 k."""
    fiber = df[df["internet_type"] == "fiber"]
    if fiber.empty:
        return True, "No fiber households, so the statement holds vacuously."
    condition = fiber["monthly_income_k"] <= 10.9
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber households have income <= 10.9 k."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All single-person households have rent below 2.5 k."""
    single = df[df["household_size"] == 1]
    if single.empty:
        return True, "No single-person households, so the statement holds vacuously."
    condition = single["rent_k"] < 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(single)} single-person households have rent < 2.5 k."
    else:
        viol = single[~condition]
        expl = f"{len(viol)} single-person households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household with no vehicles and dsl internet."""
    exists = ((df["vehicle_count"] == 0) & (df["internet_type"] == "dsl")).any()
    if exists:
        count = df[(df["vehicle_count"] == 0) & (df["internet_type"] == "dsl")].shape[0]
        expl = f"{count} household(s) have no vehicles and dsl internet."
    else:
        expl = "No household has no vehicles and dsl internet."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. All households with two vehicles have monthly income between 4.3 and 10.9 k."""
    two_vehicles = df[df["vehicle_count"] == 2]
    if two_vehicles.empty:
        return True, "No households with two vehicles, so the statement holds vacuously."
    condition = two_vehicles["monthly_income_k"].between(4.3, 10.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(two_vehicles)} households with two vehicles have income between 4.3 and 10.9 k."
    else:
        viol = two_vehicles[~condition]
        expl = f"{len(viol)} households violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one household with utility cost below 90."""
    exists = (df["utility_cost"] < 90).any()
    if exists:
        count = df[df["utility_cost"] < 90].shape[0]
        expl = f"{count} household(s) have utility cost below 90."
    else:
        expl = "No household has utility cost below 90."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. All satellite households have rent below 2.5 k."""
    satellite = df[df["internet_type"] == "satellite"]
    if satellite.empty:
        return True, "No satellite households, so the statement holds vacuously."
    condition = satellite["rent_k"] < 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(satellite)} satellite households have rent < 2.5 k."
    else:
        viol = satellite[~condition]
        expl = f"{len(viol)} satellite households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households have fewer than four vehicles."""
    condition = df["vehicle_count"] < 4
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} households have fewer than four vehicles."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} household(s) have 4 or more vehicles (counts: {', '.join(map(str, viol['vehicle_count'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All cable households have monthly income at least 4.3 k."""
    cable = df[df["internet_type"] == "cable"]
    if cable.empty:
        return True, "No cable households, so the statement holds vacuously."
    condition = cable["monthly_income_k"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable households have income >= 4.3 k."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable households violate the rule (income: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one rural household with vehicle count 3."""
    exists = ((df["region"] == "rural") & (df["vehicle_count"] == 3)).any()
    if exists:
        count = df[(df["region"] == "rural") & (df["vehicle_count"] == 3)].shape[0]
        expl = f"{count} rural household(s) have vehicle count 3."
    else:
        expl = "No rural household has vehicle count 3."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. All households with rent above 2.0 k have utility cost above 80."""
    high_rent = df[df["rent_k"] > 2.0]
    if high_rent.empty:
        return True, "No households have rent > 2.0 k, so the statement holds vacuously."
    condition = high_rent["utility_cost"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rent)} households with rent > 2.0 k have utility cost > 80."
    else:
        viol = high_rent[~condition]
        expl = f"{len(viol)} households violate the rule (utility cost: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with monthly income below 5.0 k have rent below 2.5 k."""
    low_income = df[df["monthly_income_k"] < 5.0]
    if low_income.empty:
        return True, "No households have monthly income < 5.0 k, so the statement holds vacuously."
    condition = low_income["rent_k"] < 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(low_income)} households with income < 5.0 k have rent < 2.5 k."
    else:
        viol = low_income[~condition]
        expl = f"{len(viol)} households violate the rule (rent: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household with no vehicles and satellite internet."""
    exists = ((df["vehicle_count"] == 0) & (df["internet_type"] == "satellite")).any()
    if exists:
        count = df[(df["vehicle_count"] == 0) & (df["internet_type"] == "satellite")].shape[0]
        expl = f"{count} household(s) have no vehicles and satellite internet."
    else:
        expl = "No household has no vehicles and satellite internet."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_74.csv")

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
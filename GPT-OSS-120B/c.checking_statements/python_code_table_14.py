import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with rent of 1.2 have utility cost of at least 145.9."""
    subset = df[df["rent_k"] == 1.2]
    condition = subset["utility_cost"] >= 145.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent 1.2 satisfy utility_cost >= 145.9."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (utility_cost values: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All households with monthly_income_k greater than 10 have internet type satellite or dsl."""
    subset = df[df["monthly_income_k"] > 10]
    condition = subset["internet_type"].isin(["satellite", "dsl"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑income households have internet satellite or dsl."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one suburban household with utility cost below 100."""
    exists = not df[(df["region"] == "suburban") & (df["utility_cost"] < 100)].empty
    expl = "Found at least one matching household." if exists else "No matching household found."
    return exists, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one urban household with vehicle_count 3 and rent_k 2.6."""
    exists = not df[(df["region"] == "urban") & (df["vehicle_count"] == 3) & (df["rent_k"] == 2.6)].empty
    expl = "Found at least one matching household." if exists else "No matching household found."
    return exists, expl

def stmt_5(df: pd.DataFrame):
    """5. Most households have utility cost above 120."""
    total = len(df)
    count = (df["utility_cost"] > 120).sum()
    truth = count > total / 2
    expl = f"{count}/{total} households ({count/total:.1%}) have utility_cost > 120."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a household has vehicle_count 3, then its monthly_income_k is at least 4.3."""
    subset = df[df["vehicle_count"] == 3]
    condition = subset["monthly_income_k"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with 3 vehicles meet the income threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (monthly_income_k values: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a household's internet type is fiber, then its utility cost is at least 126.2."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["utility_cost"] >= 126.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households satisfy utility_cost >= 126.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (utility_cost values: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No suburban household has rent_k greater than 2.8."""
    viol = df[(df["region"] == "suburban") & (df["rent_k"] > 2.8)]
    truth = viol.empty
    expl = "No violations found." if truth else f"{len(viol)} violations (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No household with vehicle_count 0 has monthly_income_k below 4.5."""
    viol = df[(df["vehicle_count"] == 0) & (df["monthly_income_k"] < 4.5)]
    truth = viol.empty
    expl = "No violations found." if truth else f"{len(viol)} violations (monthly_income_k values: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with household_size 6 have monthly_income_k of at most 11.1."""
    subset = df[df["household_size"] == 6]
    condition = subset["monthly_income_k"] <= 11.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑6 households meet the income ceiling."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (monthly_income_k values: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household with utility cost exactly 88.0."""
    exists = not df[df["utility_cost"] == 88.0].empty
    expl = "Found at least one matching household." if exists else "No matching household found."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one household with internet type cable and vehicle_count 0."""
    exists = not df[(df["internet_type"] == "cable") & (df["vehicle_count"] == 0)].empty
    expl = "Found at least one matching household." if exists else "No matching household found."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. If a household's monthly_income_k is less than 5, then its internet type is cable or fiber."""
    subset = df[df["monthly_income_k"] < 5]
    condition = subset["internet_type"].isin(["cable", "fiber"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑income households have cable or fiber."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most households have internet type either dsl or satellite."""
    total = len(df)
    count = df["internet_type"].isin(["dsl", "satellite"]).sum()
    truth = count > total / 2
    expl = f"{count}/{total} households ({count/total:.1%}) use dsl or satellite."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with rent_k of 2.6 have internet type satellite."""
    subset = df[df["rent_k"] == 2.6]
    condition = subset["internet_type"] == "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent 2.6 use satellite."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one suburban household with vehicle_count 0 and internet type dsl."""
    exists = not df[(df["region"] == "suburban") & (df["vehicle_count"] == 0) & (df["internet_type"] == "dsl")].empty
    expl = "Found at least one matching household." if exists else "No matching household found."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. If a household has internet type dsl, then its rent_k is at most 2.8."""
    subset = df[df["internet_type"] == "dsl"]
    condition = subset["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} dsl households have rent_k <= 2.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No household has both vehicle_count 0 and internet type fiber."""
    viol = df[(df["vehicle_count"] == 0) & (df["internet_type"] == "fiber")]
    truth = viol.empty
    expl = "No violations found." if truth else f"{len(viol)} violations."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a household is rural and has internet type fiber, then its utility cost is at least 145.9."""
    subset = df[(df["region"] == "rural") & (df["internet_type"] == "fiber")]
    condition = subset["utility_cost"] >= 145.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural fiber households meet the utility cost threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (utility_cost values: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All rural households have rent_k of at least 1.2."""
    subset = df[df["region"] == "rural"]
    condition = subset["rent_k"] >= 1.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural households have rent_k >= 1.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violations (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_14.csv")
    # Convert known numeric columns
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
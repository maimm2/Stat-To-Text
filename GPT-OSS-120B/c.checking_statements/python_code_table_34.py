import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households with rent_k of 2.2 are either urban or rural."""
    subset = df[df["rent_k"] == 2.2]
    condition = subset["region"].isin(["urban", "rural"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent_k 2.2 are in urban or rural regions."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (regions: {', '.join(viol['region'].unique())})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one suburban household with three vehicles."""
    condition = (df["region"] == "suburban") & (df["vehicle_count"] == 3)
    truth = condition.any()
    expl = "Found at least one matching household." if truth else "No suburban household with three vehicles."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households have at least one vehicle."""
    total = len(df)
    with_vehicle = (df["vehicle_count"] >= 1).sum()
    truth = with_vehicle > total / 2
    expl = f"{with_vehicle}/{total} households have ≥1 vehicle."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a household's internet type is fiber, then its utility cost is below 230."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["utility_cost"] < 230
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households have utility_cost < 230."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} fiber households violate (utility_costs: {', '.join(map(str, viol['utility_cost']))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No rural household has a rent_k below 1.5."""
    subset = df[df["region"] == "rural"]
    condition = subset["rent_k"] >= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural households have rent_k ≥ 1.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} rural households violate (rent_k: {', '.join(map(str, viol['rent_k']))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with monthly_income_k greater than 10 have rent_k of at least 2.2."""
    subset = df[df["monthly_income_k"] > 10]
    condition = subset["rent_k"] >= 2.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high-income households meet rent_k ≥ 2.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (rent_k: {', '.join(map(str, viol['rent_k']))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one urban household with zero vehicles."""
    condition = (df["region"] == "urban") & (df["vehicle_count"] == 0)
    truth = condition.any()
    expl = "Found at least one matching household." if truth else "No urban household with zero vehicles."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The most frequent household size in the data is six members."""
    vc = df["household_size"].value_counts()
    most_common_size = vc.idxmax()
    truth = most_common_size == 6
    expl = f"Most common size is {most_common_size} (count {vc.max()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a household's rent_k is 0.8, then its region is suburban."""
    subset = df[df["rent_k"] == 0.8]
    condition = subset["region"] == "suburban"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent_k 0.8 are suburban."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (regions: {', '.join(viol['region'].unique())})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No household with utility cost above 220 has a vehicle count of zero."""
    subset = df[df["utility_cost"] > 220]
    condition = subset["vehicle_count"] != 0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with utility_cost > 220 have at least one vehicle."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (vehicle_count zero)."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with internet type satellite have utility cost below 215."""
    subset = df[df["internet_type"] == "satellite"]
    condition = subset["utility_cost"] < 215
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} satellite households have utility_cost < 215."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} satellite households violate (utility_costs: {', '.join(map(str, viol['utility_cost']))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one suburban household with rent_k of 1.0."""
    condition = (df["region"] == "suburban") & (df["rent_k"] == 1.0)
    truth = condition.any()
    expl = "Found at least one matching household." if truth else "No suburban household with rent_k 1.0."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. More households have internet type cable than any other single type."""
    counts = df["internet_type"].value_counts()
    cable_count = counts.get("cable", 0)
    max_other = counts.drop(labels=["cable"], errors='ignore').max()
    truth = cable_count > max_other
    expl = f"Cable: {cable_count}, max other: {max_other}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a household's region is rural, then its vehicle count is at most 2."""
    subset = df[df["region"] == "rural"]
    condition = subset["vehicle_count"] <= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural households have vehicle_count ≤ 2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} rural households violate (vehicle_counts: {', '.join(map(str, viol['vehicle_count']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No suburban household has a utility cost exceeding 230."""
    subset = df[df["region"] == "suburban"]
    condition = subset["utility_cost"] <= 230
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households have utility_cost ≤ 230."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban households violate (utility_costs: {', '.join(map(str, viol['utility_cost']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with household_size of 1 have monthly_income_k greater than 3."""
    subset = df[df["household_size"] == 1]
    condition = subset["monthly_income_k"] > 3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑1 households have monthly_income_k > 3."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (monthly_income_k: {', '.join(map(str, viol['monthly_income_k']))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a household's internet type is DSL, then its rent_k is at most 1.5."""
    subset = df[df["internet_type"] == "DSL"]
    condition = subset["rent_k"] <= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} DSL households have rent_k ≤ 1.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} DSL households violate (rent_k: {', '.join(map(str, viol['rent_k']))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one household with vehicle count of three and internet type cable."""
    condition = (df["vehicle_count"] == 3) & (df["internet_type"] == "cable")
    truth = condition.any()
    expl = "Found at least one matching household." if truth else "No household meets both criteria."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. More households are located in urban areas than in suburban areas."""
    urban = (df["region"] == "urban").sum()
    suburban = (df["region"] == "suburban").sum()
    truth = urban > suburban
    expl = f"Urban: {urban}, Suburban: {suburban}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a household's monthly_income_k is below 4, then its utility cost is below 200."""
    subset = df[df["monthly_income_k"] < 4]
    condition = subset["utility_cost"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑income households have utility_cost < 200."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (utility_costs: {', '.join(map(str, viol['utility_cost']))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_34.csv")
    # Convert numeric columns where possible
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors='ignore')
        except Exception:
            pass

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
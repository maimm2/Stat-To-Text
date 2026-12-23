import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. If rent_k is 0.8, then utility_cost is less than or equal to 176.8."""
    subset = df[df["rent_k"] == 0.8]
    condition = subset["utility_cost"] <= 176.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rows with rent_k 0.8 satisfy utility_cost ≤ 176.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} rows violate (utility_cost values: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household with monthly_income_k greater than 10 and vehicle_count of 3."""
    subset = df[(df["monthly_income_k"] > 10) & (df["vehicle_count"] == 3)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No household meets both conditions."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Urban households are the most common region in the dataset."""
    region_counts = df["region"].value_counts()
    most_common = region_counts.idxmax()
    truth = most_common.lower() == "urban"
    expl = f"Region counts: {region_counts.to_dict()}. Most common: {most_common}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No household with internet_type dsl has rent_k less than 1.6."""
    subset = df[df["internet_type"] == "dsl"]
    condition = subset["rent_k"] >= 1.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} DSL households have rent_k ≥ 1.6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} DSL households violate (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If household size is 6, then monthly_income_k is at least 4.9."""
    subset = df[df["household_size"] == 6]
    condition = subset["monthly_income_k"] >= 4.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with size 6 have monthly_income_k ≥ 4.9."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (monthly_income_k values: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If internet_type is satellite, then rent_k is at most 2.4."""
    subset = df[df["internet_type"] == "satellite"]
    condition = subset["rent_k"] <= 2.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} satellite households have rent_k ≤ 2.4."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If monthly_income_k is above 10, then household_size is at most 6."""
    subset = df[df["monthly_income_k"] > 10]
    condition = subset["household_size"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high-income households have size ≤ 6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (household_size values: {viol['household_size'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with internet_type fiber have rent_k at least 1.1."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["rent_k"] >= 1.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households have rent_k ≥ 1.1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} fiber households violate (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All households with utility_cost above 200 have vehicle_count of at least 1."""
    subset = df[df["utility_cost"] > 200]
    condition = subset["vehicle_count"] >= 1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high utility_cost households have vehicle_count ≥ 1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (vehicle_count values: {viol['vehicle_count'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists a household with rent_k equal to 2.5 and internet_type fiber."""
    subset = df[(df["rent_k"] == 2.5) & (df["internet_type"] == "fiber")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No household matches both rent_k=2.5 and fiber."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a suburban household with vehicle_count 2 and internet_type dsl."""
    subset = df[(df["region"] == "suburban") & (df["vehicle_count"] == 2) & (df["internet_type"] == "dsl")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No suburban household matches vehicle_count=2 and DSL."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists an urban household with utility_cost exactly 84.1."""
    subset = df[(df["region"] == "urban") & (df["utility_cost"] == 84.1)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No urban household has utility_cost exactly 84.1."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No rural household has internet_type satellite."""
    subset = df[df["region"] == "rural"]
    condition = subset["internet_type"] != "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} rural households are not satellite."
    else:
        viol = subset[subset["internet_type"] == "satellite"]
        expl = f"{len(viol)} rural households have satellite internet (ids: {viol['household_id'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No household with household_size 1 has vehicle_count 2."""
    subset = df[df["household_size"] == 1]
    condition = subset["vehicle_count"] != 2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑1 households avoid vehicle_count=2."
    else:
        viol = subset[subset["vehicle_count"] == 2]
        expl = f"{len(viol)} size‑1 households have vehicle_count=2 (ids: {viol['household_id'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The most common vehicle_count is 3."""
    vc_counts = df["vehicle_count"].value_counts()
    most_common = vc_counts.idxmax()
    truth = most_common == 3
    expl = f"Vehicle count frequencies: {vc_counts.to_dict()}. Most common: {most_common}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If region is suburban, then rent_k is at least 0.8."""
    subset = df[df["region"] == "suburban"]
    condition = subset["rent_k"] >= 0.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households have rent_k ≥ 0.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban households violate (rent_k values: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If household_size is 4, then monthly_income_k is between 4.5 and 10.9."""
    subset = df[df["household_size"] == 4]
    condition = subset["monthly_income_k"].between(4.5, 10.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑4 households have income in [4.5, 10.9]."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (monthly_income_k values: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists a household with utility_cost exactly 120.1."""
    subset = df[df["utility_cost"] == 120.1]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No household has utility_cost exactly 120.1."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists a household with vehicle_count 0 and internet_type fiber."""
    subset = df[(df["vehicle_count"] == 0) & (df["internet_type"] == "fiber")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching household(s) (ids: {subset['household_id'].tolist()})."
    else:
        expl = "No household matches vehicle_count=0 and fiber."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with rent_k greater than 2.0 have utility_cost at least 85.1."""
    subset = df[df["rent_k"] > 2.0]
    condition = subset["utility_cost"] >= 85.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent_k > 2.0 have utility_cost ≥ 85.1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households violate (utility_cost values: {viol['utility_cost'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_74.csv")

    # Convert numeric columns where possible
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
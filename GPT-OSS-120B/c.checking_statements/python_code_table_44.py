import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """All households have rent_k less than 3."""
    condition = df["rent_k"] < 3
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} households have rent_k < 3."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} households violate (rent_k values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """All rural households have utility_cost at least 83.5."""
    rural = df[df["region"] == "rural"]
    condition = rural["utility_cost"] >= 83.5
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have utility_cost >= 83.5."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households violate (utility_cost values: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """If vehicle_count is 0 then internet_type is fiber."""
    subset = df[df["vehicle_count"] == 0]
    condition = subset["internet_type"] == "fiber"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with vehicle_count 0 use fiber."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households with vehicle_count 0 do not use fiber (internet_type: {', '.join(viol['internet_type'].tolist())})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """If household_size is 1 then internet_type is cable."""
    subset = df[df["household_size"] == 1]
    condition = subset["internet_type"] == "cable"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} single‑person households use cable."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} single‑person households do not use cable (internet_type: {', '.join(viol['internet_type'].tolist())})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """If monthly_income_k > 10 then internet_type is satellite."""
    subset = df[df["monthly_income_k"] > 10]
    condition = subset["internet_type"] == "satellite"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with income >10k use satellite."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} high‑income households do not use satellite (internet_type: {', '.join(viol['internet_type'].tolist())})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """There exists at least one urban household with rent_k greater than 2.5."""
    subset = df[(df["region"] == "urban") & (df["rent_k"] > 2.5)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} urban household(s) with rent_k > 2.5."
    else:
        expl = "No urban household has rent_k > 2.5."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """There exists at least one suburban household with utility_cost below 100."""
    subset = df[(df["region"] == "suburban") & (df["utility_cost"] < 100)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} suburban household(s) with utility_cost < 100."
    else:
        expl = "No suburban household has utility_cost < 100."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """There exists at least one household with vehicle_count 3 and internet_type dsl."""
    subset = df[(df["vehicle_count"] == 3) & (df["internet_type"] == "dsl")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} household(s) with 3 vehicles and DSL."
    else:
        expl = "No household has 3 vehicles and DSL."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """There exists at least one suburban household with internet_type satellite."""
    subset = df[(df["region"] == "suburban") & (df["internet_type"] == "satellite")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} suburban household(s) using satellite."
    else:
        expl = "No suburban household uses satellite."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """There exists at least one rural household with vehicle_count 3."""
    subset = df[(df["region"] == "rural") & (df["vehicle_count"] == 3)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} rural household(s) with 3 vehicles."
    else:
        expl = "No rural household has 3 vehicles."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """More than half of households use cable or fiber internet."""
    total = len(df)
    count = df["internet_type"].isin(["cable", "fiber"]).sum()
    truth = count > total / 2
    expl = f"{count}/{total} households ({count/total:.1%}) use cable or fiber."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """Most households have household_size of 4 or less."""
    total = len(df)
    count = (df["household_size"] <= 4).sum()
    truth = count > total / 2
    expl = f"{count}/{total} households ({count/total:.1%}) have size <= 4."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """No household with internet_type dsl has vehicle_count 0."""
    subset = df[df["internet_type"] == "dsl"]
    condition = subset["vehicle_count"] != 0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} DSL households have vehicle_count > 0."
    else:
        viol = subset[subset["vehicle_count"] == 0]
        expl = f"{len(viol)} DSL household(s) have vehicle_count 0 (household_id: {', '.join(map(str, viol['household_id'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """No rural household has internet_type satellite and rent_k greater than 2."""
    subset = df[df["region"] == "rural"]
    condition = ~((subset["internet_type"] == "satellite") & (subset["rent_k"] > 2))
    truth = condition.all()
    if truth:
        expl = "No rural household violates the satellite & rent_k > 2 rule."
    else:
        viol = subset[(subset["internet_type"] == "satellite") & (subset["rent_k"] > 2)]
        expl = f"{len(viol)} rural household(s) have satellite and rent_k > 2 (household_id: {', '.join(map(str, viol['household_id'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """No urban household has utility_cost below 130."""
    subset = df[df["region"] == "urban"]
    condition = subset["utility_cost"] >= 130
    truth = condition.all()
    if truth:
        expl = "All urban households have utility_cost >= 130."
    else:
        viol = subset[subset["utility_cost"] < 130]
        expl = f"{len(viol)} urban household(s) have utility_cost < 130 (values: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """If household_size is 6 then monthly_income_k is less than 8."""
    subset = df[df["household_size"] == 6]
    condition = subset["monthly_income_k"] < 8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with size 6 have income < 8k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} size‑6 households have income >= 8k (income values: {', '.join(map(str, viol['monthly_income_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """If region is suburban then rent_k is at most 2.0."""
    subset = df[df["region"] == "suburban"]
    condition = subset["rent_k"] <= 2.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households have rent_k <= 2.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban households exceed rent_k 2.0 (rent_k values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """If internet_type is satellite then utility_cost is at least 90."""
    subset = df[df["internet_type"] == "satellite"]
    condition = subset["utility_cost"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} satellite users have utility_cost >= 90."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} satellite users have utility_cost < 90 (values: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """If internet_type is cable then utility_cost is at least 83.5."""
    subset = df[df["internet_type"] == "cable"]
    condition = subset["utility_cost"] >= 83.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cable users have utility_cost >= 83.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cable users have utility_cost < 83.5 (values: {', '.join(map(str, viol['utility_cost'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """If region is urban then rent_k is at least 1.2."""
    subset = df[df["region"] == "urban"]
    condition = subset["rent_k"] >= 1.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} urban households have rent_k >= 1.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} urban households have rent_k < 1.2 (values: {', '.join(map(str, viol['rent_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_44.csv")
    # Convert numeric columns
    numeric_cols = ["household_id", "household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
    for col in numeric_cols:
        if col in df.columns:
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
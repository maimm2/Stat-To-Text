import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All cable internet households have vehicle count no greater than 3."""
    subset = df[df["internet_type"] == "cable"]
    condition = subset["vehicle_count"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cable households have ≤3 vehicles."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cable households violate (vehicle counts: {viol['vehicle_count'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one suburban household with utility cost below 100."""
    subset = df[(df["region"] == "suburban") & (df["utility_cost"] < 100)]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching household(s)." if truth else "No suburban household has utility cost < 100."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households have monthly income exceeding $5,000."""
    condition = df["monthly_income_k"] > 5
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} households exceed $5k."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No urban household uses DSL internet."""
    subset = df[(df["region"] == "urban") & (df["internet_type"] == "DSL")]
    truth = subset.empty
    expl = "No urban household uses DSL." if truth else f"{len(subset)} urban household(s) use DSL."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If household size is 1, then rent is at least $1.8k."""
    subset = df[df["household_size"] == 1]
    condition = subset["rent_k"] >= 1.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑1 households have rent ≥1.8k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} size‑1 households violate (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If rent exceeds $2.5k, the household is in a rural region."""
    subset = df[df["rent_k"] > 2.5]
    condition = subset["region"] == "rural"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent >2.5k are rural."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households with rent >2.5k are not rural (regions: {viol['region'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If internet type is satellite, then utility cost does not exceed $226.6k."""
    subset = df[df["internet_type"] == "satellite"]
    condition = subset["utility_cost"] <= 226.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} satellite households have utility ≤226.6k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} satellite households violate (utility costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with monthly income of $10k or more have rent of $2.8k or less."""
    subset = df[df["monthly_income_k"] >= 10]
    condition = subset["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑income households have rent ≤2.8k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} high‑income households violate (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All suburban households have internet type fiber or satellite."""
    subset = df[df["region"] == "suburban"]
    condition = subset["internet_type"].isin(["fiber", "satellite"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} suburban households use fiber or satellite."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} suburban households violate (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one rural household with zero vehicles."""
    subset = df[(df["region"] == "rural") & (df["vehicle_count"] == 0)]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching household(s)." if truth else "No rural household has zero vehicles."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one urban household with three vehicles."""
    subset = df[(df["region"] == "urban") & (df["vehicle_count"] == 3)]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching household(s)." if truth else "No urban household has three vehicles."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most households have utility cost greater than $120,000."""
    condition = df["utility_cost"] > 120
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} households have utility >120k."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No fiber internet household has rent less than $1.3k."""
    subset = df[df["internet_type"] == "fiber"]
    condition = subset["rent_k"] >= 1.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} fiber households have rent ≥1.3k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} fiber households violate (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If household size is 6, then monthly income does not exceed $9.3k."""
    subset = df[df["household_size"] == 6]
    condition = subset["monthly_income_k"] <= 9.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} size‑6 households have income ≤9.3k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} size‑6 households violate (incomes: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a household has no vehicles, its rent is at least $1.7k."""
    subset = df[df["vehicle_count"] == 0]
    condition = subset["rent_k"] >= 1.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} zero‑vehicle households have rent ≥1.7k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} zero‑vehicle households violate (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All urban households use cable, fiber, or satellite internet."""
    subset = df[df["region"] == "urban"]
    condition = subset["internet_type"].isin(["cable", "fiber", "satellite"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} urban households use allowed internet types."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} urban households violate (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists a household with utility cost of $90.2k."""
    subset = df[df["utility_cost"] == 90.2]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching household(s)." if truth else "No household has utility cost exactly 90.2k."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If monthly income exceeds $11k, the rent is $2.1k or less."""
    subset = df[df["monthly_income_k"] > 11]
    condition = subset["rent_k"] <= 2.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑income households have rent ≤2.1k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} high‑income households violate (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households paying $2.2k rent have either cable or satellite internet."""
    subset = df[df["rent_k"] == 2.2]
    condition = subset["internet_type"].isin(["cable", "satellite"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} households with rent 2.2k have allowed internet types."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} households with rent 2.2k violate (internet types: {viol['internet_type'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The household with the highest utility cost is a rural household that uses satellite internet."""
    max_val = df["utility_cost"].max()
    top = df[df["utility_cost"] == max_val]
    # If multiple tie, check all satisfy condition
    condition = (top["region"] == "rural") & (top["internet_type"] == "satellite")
    truth = condition.all()
    if truth:
        expl = f"Highest utility cost {max_val}k belongs to {len(top)} household(s) that are rural and satellite."
    else:
        viol = top[~condition]
        expl = f"Highest utility cost {max_val}k has {len(viol)} household(s) not meeting criteria (regions: {viol['region'].tolist()}, internet: {viol['internet_type'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_94.csv")
    # Convert columns that should be numeric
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
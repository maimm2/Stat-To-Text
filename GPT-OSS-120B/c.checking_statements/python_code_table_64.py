import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df):
    """All urban households with internet type fiber have rent at most 2.4k."""
    subset = df[(df["region"] == "urban") & (df["internet_type"] == "fiber")]
    if subset.empty:
        return True, "No urban fiber households to check (vacuously true)."
    condition = subset["rent_k"] <= 2.4
    if condition.all():
        return True, f"All {len(subset)} matching households have rent ≤ 2.4k."
    viol = subset[~condition]
    return False, f"{len(viol)} households exceed 2.4k rent (max rent: {viol['rent_k'].max()}k)."

def stmt_2(df):
    """All suburban households have household size 5."""
    subset = df[df["region"] == "suburban"]
    if subset.empty:
        return True, "No suburban households (vacuously true)."
    condition = subset["household_size"] == 5
    if condition.all():
        return True, f"All {len(subset)} suburban households have size 5."
    viol = subset[~condition]
    return False, f"{len(viol)} suburban households have different sizes (e.g., {viol['household_size'].iloc[0]})."

def stmt_3(df):
    """All rural households have vehicle count no greater than 3."""
    subset = df[df["region"] == "rural"]
    if subset.empty:
        return True, "No rural households (vacuously true)."
    condition = subset["vehicle_count"] <= 3
    if condition.all():
        return True, f"All {len(subset)} rural households have vehicle count ≤ 3."
    viol = subset[~condition]
    return False, f"{len(viol)} rural households exceed 3 vehicles (max: {viol['vehicle_count'].max()})."

def stmt_4(df):
    """All households with internet type satellite have rent no more than 1.4k."""
    subset = df[df["internet_type"] == "satellite"]
    if subset.empty:
        return True, "No satellite internet households (vacuously true)."
    condition = subset["rent_k"] <= 1.4
    if condition.all():
        return True, f"All {len(subset)} satellite households have rent ≤ 1.4k."
    viol = subset[~condition]
    return False, f"{len(viol)} satellite households exceed 1.4k rent (max: {viol['rent_k'].max()}k)."

def stmt_5(df):
    """All households with vehicle count 0 have internet type either cable or fiber."""
    subset = df[df["vehicle_count"] == 0]
    if subset.empty:
        return True, "No households with 0 vehicles (vacuously true)."
    condition = subset["internet_type"].isin(["cable", "fiber"])
    if condition.all():
        return True, f"All {len(subset)} zero‑vehicle households have cable or fiber."
    viol = subset[~condition]
    return False, f"{len(viol)} zero‑vehicle households have other internet types (e.g., {viol['internet_type'].iloc[0]})."

def stmt_6(df):
    """All households with household size 1 have utility cost above 84k."""
    subset = df[df["household_size"] == 1]
    if subset.empty:
        return True, "No households of size 1 (vacuously true)."
    condition = subset["utility_cost"] > 84
    if condition.all():
        return True, f"All {len(subset)} size‑1 households have utility cost > 84k."
    viol = subset[~condition]
    return False, f"{len(viol)} size‑1 households have utility ≤ 84k (min: {viol['utility_cost'].min()}k)."

def stmt_7(df):
    """All households with rent of 2.0k have internet type fiber."""
    subset = df[df["rent_k"] == 2.0]
    if subset.empty:
        return True, "No households with rent exactly 2.0k (vacuously true)."
    condition = subset["internet_type"] == "fiber"
    if condition.all():
        return True, f"All {len(subset)} households renting 2.0k use fiber."
    viol = subset[~condition]
    return False, f"{len(viol)} households renting 2.0k use other internet types (e.g., {viol['internet_type'].iloc[0]})."

def stmt_8(df):
    """All households with internet type DSL are located in either rural or suburban regions."""
    subset = df[df["internet_type"] == "DSL"]
    if subset.empty:
        return True, "No DSL households (vacuously true)."
    condition = subset["region"].isin(["rural", "suburban"])
    if condition.all():
        return True, f"All {len(subset)} DSL households are rural or suburban."
    viol = subset[~condition]
    return False, f"{len(viol)} DSL households are in other regions (e.g., {viol['region'].iloc[0]})."

def stmt_9(df):
    """All households with vehicle count 3 have monthly income at least 5.8k."""
    subset = df[df["vehicle_count"] == 3]
    if subset.empty:
        return True, "No households with 3 vehicles (vacuously true)."
    condition = subset["monthly_income_k"] >= 5.8
    if condition.all():
        return True, f"All {len(subset)} three‑vehicle households earn ≥ 5.8k."
    viol = subset[~condition]
    return False, f"{len(viol)} three‑vehicle households earn less (min: {viol['monthly_income_k'].min()}k)."

def stmt_10(df):
    """All households with household size 5 have internet type either fiber or DSL."""
    subset = df[df["household_size"] == 5]
    if subset.empty:
        return True, "No households of size 5 (vacuously true)."
    condition = subset["internet_type"].isin(["fiber", "DSL"])
    if condition.all():
        return True, f"All {len(subset)} size‑5 households have fiber or DSL."
    viol = subset[~condition]
    return False, f"{len(viol)} size‑5 households have other internet types (e.g., {viol['internet_type'].iloc[0]})."

def stmt_11(df):
    """There exists at least one rural household with internet type satellite."""
    exists = ((df["region"] == "rural") & (df["internet_type"] == "satellite")).any()
    if exists:
        return True, "At least one rural satellite household found."
    return False, "No rural household uses satellite internet."

def stmt_12(df):
    """There exists at least one household with monthly income exactly 10.3k."""
    exists = (df["monthly_income_k"] == 10.3).any()
    if exists:
        return True, "At least one household has income exactly 10.3k."
    return False, "No household has income exactly 10.3k."

def stmt_13(df):
    """There exists at least one urban household with vehicle count 2."""
    exists = ((df["region"] == "urban") & (df["vehicle_count"] == 2)).any()
    if exists:
        return True, "At least one urban household has 2 vehicles."
    return False, "No urban household has 2 vehicles."

def stmt_14(df):
    """There exists at least one household with vehicle count 0 and internet type cable."""
    exists = ((df["vehicle_count"] == 0) & (df["internet_type"] == "cable")).any()
    if exists:
        return True, "At least one zero‑vehicle household uses cable."
    return False, "No zero‑vehicle household uses cable."

def stmt_15(df):
    """There exists at least one urban household with utility cost below 90k."""
    exists = ((df["region"] == "urban") & (df["utility_cost"] < 90)).any()
    if exists:
        return True, "At least one urban household has utility cost < 90k."
    return False, "No urban household has utility cost below 90k."

def stmt_16(df):
    """Most households have monthly income of at least 6k."""
    total = len(df)
    count = (df["monthly_income_k"] >= 6).sum()
    truth = count / total > 0.5
    return truth, f"{count}/{total} households ({count/total:.1%}) have income ≥ 6k."

def stmt_17(df):
    """Most households have vehicle count of 0 or 3."""
    total = len(df)
    count = df["vehicle_count"].isin([0, 3]).sum()
    truth = count / total > 0.5
    return truth, f"{count}/{total} households ({count/total:.1%}) have 0 or 3 vehicles."

def stmt_18(df):
    """Most households have internet type either fiber or cable."""
    total = len(df)
    count = df["internet_type"].isin(["fiber", "cable"]).sum()
    truth = count / total > 0.5
    return truth, f"{count}/{total} households ({count/total:.1%}) use fiber or cable."

def stmt_19(df):
    """Most households have rent less than 2.0k."""
    total = len(df)
    count = (df["rent_k"] < 2.0).sum()
    truth = count / total > 0.5
    return truth, f"{count}/{total} households ({count/total:.1%}) rent < 2.0k."

def stmt_20(df):
    """If a household's size is 6, then its monthly income is at most 9.2k."""
    subset = df[df["household_size"] == 6]
    if subset.empty:
        return True, "No households of size 6 (vacuously true)."
    condition = subset["monthly_income_k"] <= 9.2
    if condition.all():
        return True, f"All {len(subset)} size‑6 households earn ≤ 9.2k."
    viol = subset[~condition]
    return False, f"{len(viol)} size‑6 households exceed 9.2k (max: {viol['monthly_income_k'].max()}k)."

def main():
    df = pd.read_csv("./GPT-3-Tables/table_64.csv")
    # Convert numeric columns where possible
    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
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
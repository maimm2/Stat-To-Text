import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of at least 2.9k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(2.9).all())

    if truth:
        expl = f"No households have a monthly income less than 2.9k."
    else:
        preview = local[local["monthly_income_k"] < 2.9].to_dict(orient="records")
        expl = f"Found households with a monthly income less than 2.9k: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household in the table with a vehicle count of 3."""

    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].eq(3).any())

    if truth:
        expl = f"At least one household has a vehicle count of 3."
    else:
        expl = f"No households have a vehicle count of 3."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all households in the table, if the household size is 1, then the monthly income is at least 7.4k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["household_size"].eq(1)
    consequent = local["monthly_income_k"].ge(7.4)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most households in the table have a monthly income of at least 6.1k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(6.1).mode().eq(6.1).all())

    if truth:
        expl = f"Most households have a monthly income of at least 6.1k."
    else:
        preview = local[local["monthly_income_k"] < 6.1].to_dict(orient="records")
        expl = f"Most households do not have a monthly income of at least 6.1k: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No households in the table have a vehicle count of 0 and a monthly income of less than 3.2k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool((local["vehicle_count"].eq(0) & local["monthly_income_k"].lt(3.2)).empty)

    if truth:
        expl = f"No households have a vehicle count of 0 and a monthly income less than 3.2k."
    else:
        preview = local[(local["vehicle_count"].eq(0) & local["monthly_income_k"].lt(3.2))].to_dict(orient="records")
        expl = f"Found households with a vehicle count of 0 and a monthly income less than 3.2k: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a household is in the suburban region, then the monthly income is at least 6.0k."""

    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["region"].isin(["suburban"])
    consequent = local["monthly_income_k"].ge(6.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households in the table with a monthly income of at least 9.8k have a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["monthly_income_k"].ge(9.8)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one household in the table with a utility cost of at least 127.0k."""

    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    truth = bool(local["utility_cost"].ge(127.0).any())

    if truth:
        expl = f"At least one household has a utility cost of at least 127.0k."
    else:
        expl = f"No households have a utility cost of at least 127.0k."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all households in the table, if the household size is 6, then the monthly income is at least 7.6k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["household_size"].eq(6)
    consequent = local["monthly_income_k"].ge(7.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most households in the table have a household size of at least 2."""

    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    truth = bool(local["household_size"].ge(2).mode().eq(2).all())

    if truth:
        expl = f"Most households have a household size of at least 2."
    else:
        preview = local[local["household_size"] < 2].to_dict(orient="records")
        expl = f"Most households do not have a household size of at least 2: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No households in the table have a monthly income of less than 2.9k and a vehicle count of at least 2."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool((local["monthly_income_k"].lt(2.9) & local["vehicle_count"].ge(2)).empty)

    if truth:
        expl = f"No households have a monthly income less than 2.9k and a vehicle count of at least 2."
    else:
        preview = local[(local["monthly_income_k"].lt(2.9) & local["vehicle_count"].ge(2))].to_dict(orient="records")
        expl = f"Found households with a monthly income less than 2.9k and a vehicle count of at least 2: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a household has a monthly income of at least 10.9k, then the household size is at least 5."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["monthly_income_k"].ge(10.9)
    consequent = local["household_size"].ge(5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All households in the table with a monthly income of at least 6.4k have a vehicle count of at most 2."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["monthly_income_k"].ge(6.4)
    consequent = local["vehicle_count"].le(2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one household in the table with a rent of at least 2.3k."""

    needed = ["rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    truth = bool(local["rent_k"].ge(2.3).any())

    if truth:
        expl = f"At least one household has a rent of at least 2.3k."
    else:
        expl = f"No households have a rent of at least 2.3k."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all households in the table, if the household size is 5, then the monthly income is at least 9.9k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["household_size"].eq(5)
    consequent = local["monthly_income_k"].ge(9.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most households in the table have a monthly income of at least 6.9k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(6.9).mode().eq(6.9).all())

    if truth:
        expl = f"Most households have a monthly income of at least 6.9k."
    else:
        preview = local[local["monthly_income_k"] < 6.9].to_dict(orient="records")
        expl = f"Most households do not have a monthly income of at least 6.9k: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No households in the table have a monthly income of less than 2.9k and a utility cost of at least 127.0k."""

    needed = ["monthly_income_k", "utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool((local["monthly_income_k"].lt(2.9) & local["utility_cost"].ge(127.0)).empty)

    if truth:
        expl = f"No households have a monthly income less than 2.9k and a utility cost of at least 127.0k."
    else:
        preview = local[(local["monthly_income_k"].lt(2.9) & local["utility_cost"].ge(127.0))].to_dict(orient="records")
        expl = f"Found households with a monthly income less than 2.9k and a utility cost of at least 127.0k: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household is in the urban region, then the monthly income is at least 3.2k."""

    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["region"].isin(["urban"])
    consequent = local["monthly_income_k"].ge(3.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households in the table with a monthly income of at least 8.5k have a vehicle count of at most 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["monthly_income_k"].ge(8.5)
    consequent = local["vehicle_count"].le(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household in the table with an internet type of fiber."""

    needed = ["internet_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["internet_type"] = local["internet_type"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["internet_type"])

    truth = bool(local["internet_type"].isin(["fiber"]).any())

    if truth:
        expl = f"At least one household has an internet type of fiber."
    else:
        expl = f"No households have an internet type of fiber."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_24.csv")
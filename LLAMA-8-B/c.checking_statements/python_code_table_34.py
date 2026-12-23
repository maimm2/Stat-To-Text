import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of at least 2.8k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(2.8).all())

    if truth:
        expl = f"All households have a monthly income of at least 2.8k."
    else:
        preview = local[local["monthly_income_k"] < 2.8].to_dict(orient="records")
        expl = f"Some households have a monthly income less than 2.8k. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household in the table with a vehicle count of 0."""

    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].eq(0).any())

    if truth:
        expl = f"There exists at least one household with a vehicle count of 0."
    else:
        expl = f"No household has a vehicle count of 0."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households in the table have a household size of 3 or more."""

    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    truth = bool(local["household_size"].ge(3).mode().eq(1).any())

    if truth:
        expl = f"Most households have a household size of 3 or more."
    else:
        preview = local[local["household_size"] < 3].to_dict(orient="records")
        expl = f"Some households have a household size less than 3. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No households in the table have a monthly income of less than 2.8k and a vehicle count of 0."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].lt(2.8)) & (local["vehicle_count"].eq(0))).all()

    if truth:
        expl = f"No household has a monthly income less than 2.8k and a vehicle count of 0."
    else:
        preview = local[(local["monthly_income_k"].lt(2.8)) & (local["vehicle_count"].eq(0))].to_dict(orient="records")
        expl = f"Some households have a monthly income less than 2.8k and a vehicle count of 0. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a household has a monthly income of at least 9.9k, then it has a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(9.9)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households in the table with a monthly income of at least 9.9k have a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(9.9)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All households with a monthly income of at least 9.9k have a vehicle count of at least 1."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Some households with a monthly income of at least 9.9k have a vehicle count less than 1. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one household in the table with a monthly income of at least 9.9k and a vehicle count of 0."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].ge(9.9)) & (local["vehicle_count"].eq(0))).any()

    if truth:
        expl = f"There exists at least one household with a monthly income of at least 9.9k and a vehicle count of 0."
    else:
        expl = f"No household has a monthly income of at least 9.9k and a vehicle count of 0."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most households in the table have a monthly income of at least 4.0k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(4.0).mode().eq(1).any())

    if truth:
        expl = f"Most households have a monthly income of at least 4.0k."
    else:
        preview = local[local["monthly_income_k"] < 4.0].to_dict(orient="records")
        expl = f"Some households have a monthly income less than 4.0k. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a household has a monthly income of at least 4.0k, then it has a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(4.0)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households in the table with a monthly income of at least 4.0k have a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(4.0)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All households with a monthly income of at least 4.0k have a vehicle count of at least 1."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Some households with a monthly income of at least 4.0k have a vehicle count less than 1. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household in the table with a monthly income of less than 4.0k and a vehicle count of 0."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].lt(4.0)) & (local["vehicle_count"].eq(0))).any()

    if truth:
        expl = f"There exists at least one household with a monthly income of less than 4.0k and a vehicle count of 0."
    else:
        expl = f"No household has a monthly income of less than 4.0k and a vehicle count of 0."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No households in the table have a monthly income of at least 11.2k and a vehicle count of 0."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].ge(11.2)) & (local["vehicle_count"].eq(0))).all()

    if truth:
        expl = f"No household has a monthly income of at least 11.2k and a vehicle count of 0."
    else:
        preview = local[(local["monthly_income_k"].ge(11.2)) & (local["vehicle_count"].eq(0))].to_dict(orient="records")
        expl = f"Some households have a monthly income of at least 11.2k and a vehicle count of 0. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a household has a monthly income of at least 11.2k, then it has a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(11.2)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households in the table with a monthly income of at least 11.2k have a vehicle count of at least 1."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(11.2)
    consequent = local["vehicle_count"].ge(1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All households with a monthly income of at least 11.2k have a vehicle count of at least 1."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Some households with a monthly income of at least 11.2k have a vehicle count less than 1. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one household in the table with a monthly income of less than 11.2k and a vehicle count of 0."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].lt(11.2)) & (local["vehicle_count"].eq(0))).any()

    if truth:
        expl = f"There exists at least one household with a monthly income of less than 11.2k and a vehicle count of 0."
    else:
        expl = f"No household has a monthly income of less than 11.2k and a vehicle count of 0."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most households in the table have a vehicle count of at least 1."""

    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].ge(1).mode().eq(1).any())

    if truth:
        expl = f"Most households have a vehicle count of at least 1."
    else:
        preview = local[local["vehicle_count"] < 1].to_dict(orient="records")
        expl = f"Some households have a vehicle count less than 1. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a household has a vehicle count of 0, then it has a monthly income of less than 4.0k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"].eq(0)
    consequent = local["monthly_income_k"].lt(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All households in the table with a vehicle count of 0 have a monthly income of less than 4.0k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"].eq(0)
    consequent = local["monthly_income_k"].lt(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All households with a vehicle count of 0 have a monthly income of less than 4.0k."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Some households with a vehicle count of 0 have a monthly income of at least 4.0k. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one household in the table with a vehicle count of at least 1 and a monthly income of at least 4.0k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    truth = bool((local["vehicle_count"].ge(1)) & (local["monthly_income_k"].ge(4.0))).any()

    if truth:
        expl = f"There exists at least one household with a vehicle count of at least 1 and a monthly income of at least 4.0k."
    else:
        expl = f"No household has a vehicle count of at least 1 and a monthly income of at least 4.0k."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No households in the table have a vehicle count of 0 and a monthly income of at least 4.0k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    truth = bool((local["vehicle_count"].eq(0)) & (local["monthly_income_k"].ge(4.0))).all()

    if truth:
        expl = f"No household has a vehicle count of 0 and a monthly income of at least 4.0k."
    else:
        preview = local[(local["vehicle_count"].eq(0)) & (local["monthly_income_k"].ge(4.0))].to_dict(orient="records")
        expl = f"Some households have a vehicle count of 0 and a monthly income of at least 4.0k. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_34.csv")
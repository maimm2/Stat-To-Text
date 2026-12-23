import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of at least 4.9k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(4.9).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] < 4.9])} violating rows. Violating rows: {preview}."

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
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(local[local['vehicle_count'] != 3])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all households in the table, if the household size is 4 or more, then the monthly income is at least 6.9k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"].ge(4)
    consequent = local["monthly_income_k"].ge(6.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most households in the table have a monthly income of less than 10k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].lt(10).mode().iloc[0])

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] >= 10])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No households in the table have a vehicle count of 0 and a monthly income of less than 5k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = (local["vehicle_count"].eq(0)) & (local["monthly_income_k"].lt(5))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a household has a monthly income of at least 9k, then the household size is 4 or more."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    antecedent = local["monthly_income_k"].ge(9)
    consequent = local["household_size"].ge(4)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All households in the table with a monthly income of at least 10k have a vehicle count of 1 or more."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(10)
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
    """8. There exists at least one household in the table with a monthly income of less than 5k and a vehicle count of 2."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = (local["monthly_income_k"].lt(5)) & (local["vehicle_count"].eq(2))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all households in the table, if the household size is 1, then the monthly income is at least 10.9k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"].eq(1)
    consequent = local["monthly_income_k"].ge(10.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most households in the table have a monthly income of at least 5k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(5).mode().iloc[0])

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] < 5])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No households in the table have a vehicle count of 3 and a monthly income of less than 9k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = (local["vehicle_count"].eq(3)) & (local["monthly_income_k"].lt(9))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a household has a vehicle count of 2, then the monthly income is at least 7k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"].eq(2)
    consequent = local["monthly_income_k"].ge(7)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All households in the table with a monthly income of at least 4.5k have a vehicle count of 0 or more."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(4.5)
    consequent = local["vehicle_count"].ge(0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one household in the table with a vehicle count of 1 and a monthly income of at least 9k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = (local["vehicle_count"].eq(1)) & (local["monthly_income_k"].ge(9))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all households in the table, if the household size is 6, then the monthly income is at least 10.2k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"].eq(6)
    consequent = local["monthly_income_k"].ge(10.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most households in the table have a vehicle count of 1 or more."""

    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].ge(1).mode().iloc[0])

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(local[local['vehicle_count'] == 0])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No households in the table have a vehicle count of 2 and a monthly income of less than 4.5k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = (local["vehicle_count"].eq(2)) & (local["monthly_income_k"].lt(4.5))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household has a monthly income of at least 10.3k, then the household size is 2 or more."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    antecedent = local["monthly_income_k"].ge(10.3)
    consequent = local["household_size"].ge(2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households in the table with a vehicle count of 3 have a monthly income of at least 9.4k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"].eq(3)
    consequent = local["monthly_income_k"].ge(9.4)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household in the table with a vehicle count of 0 and a monthly income of at least 6.9k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = (local["vehicle_count"].eq(0)) & (local["monthly_income_k"].ge(6.9))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_74.csv")
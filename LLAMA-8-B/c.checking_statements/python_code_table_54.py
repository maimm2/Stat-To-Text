import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of at least 4.6k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(4.6).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] < 4.6])} violating rows. Violating rows: {preview}."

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
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(local[local['vehicle_count'] != 0])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households in the table have a household size of 5 or more."""

    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    truth = bool(local["household_size"].ge(5).mode().eq(1).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["household_size"]].to_dict(orient="records")
        expl = f"Found {len(local[local['household_size'] < 5])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No households in the table have a monthly income of less than 4.9k and a vehicle count of 3."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].lt(4.9) & local["vehicle_count"].eq(3)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_income_k'] >= 4.9) | (local['vehicle_count'] != 3)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a household is in the suburban region, then its monthly income is at least 5.6k."""

    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["region"].astype(str).str.strip().eq("suburban")
    consequent = local["monthly_income_k"].ge(5.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All households with a monthly income of at least 10.8k have a vehicle count of 3."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["monthly_income_k"].ge(10.8) & local["vehicle_count"].ne(3)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_income_k'] < 10.8) | (local['vehicle_count'] == 3)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one household in the table with a utility cost of at least 120.3k."""

    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    truth = bool(local["utility_cost"].ge(120.3).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["utility_cost"]].to_dict(orient="records")
        expl = f"Found {len(local[local['utility_cost'] < 120.3])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all households with a vehicle count of 3, their monthly income is at least 9.3k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    truth = bool((local["vehicle_count"].eq(3) & local["monthly_income_k"].lt(9.3)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['vehicle_count'] != 3) | (local['monthly_income_k'] >= 9.3)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most households in the table have a monthly income of at least 9.8k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(9.8).mode().eq(1).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] < 9.8])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a household has a vehicle count of 2, then its monthly income is at least 4.9k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["vehicle_count"].eq(2)
    consequent = local["monthly_income_k"].ge(4.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All households with a monthly income of at least 11.5k have a household size of 5 or more."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    truth = bool((local["monthly_income_k"].ge(11.5) & local["household_size"].lt(5)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_income_k'] < 11.5) | (local['household_size'] >= 5)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one household in the table with a rent of 2.5k."""

    needed = ["rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    truth = bool(local["rent_k"].eq(2.5).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["rent_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['rent_k'] != 2.5])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all households in the suburban region, their monthly income is at least 5.6k."""

    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["region"].astype(str).str.strip().eq("suburban")
    consequent = local["monthly_income_k"].ge(5.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No households in the table have a monthly income of less than 4.6k and a household size of 6."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    truth = bool((local["monthly_income_k"].lt(4.6) & local["household_size"].eq(6)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_income_k'] >= 4.6) | (local['household_size'] != 6)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a household has a monthly income of at least 10.3k, then its vehicle count is 3."""

    needed = ["monthly_income_k", "vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "vehicle_count"])

    antecedent = local["monthly_income_k"].ge(10.3)
    consequent = local["vehicle_count"].eq(3)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_income_k", "vehicle_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All households with a household size of 5 or more have a monthly income of at least 9.3k."""

    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    truth = bool((local["household_size"].ge(5) & local["monthly_income_k"].lt(9.3)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["household_size", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['household_size'] < 5) | (local['monthly_income_k'] >= 9.3)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one household in the table with a utility cost of at least 173.0k."""

    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    truth = bool(local["utility_cost"].ge(173.0).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["utility_cost"]].to_dict(orient="records")
        expl = f"Found {len(local[local['utility_cost'] < 173.0])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all households with a monthly income of at least 9.9k, their household size is 5 or more."""

    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    truth = bool((local["monthly_income_k"].ge(9.9) & local["household_size"].lt(5)).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k", "household_size"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_income_k'] < 9.9) | (local['household_size'] >= 5)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most households in the table have a monthly income of at least 9.3k."""

    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].ge(9.3).mode().eq(1).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_income_k'] < 9.3])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a household has a vehicle count of 0, then its monthly income is at least 8.8k."""

    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["vehicle_count"].eq(0)
    consequent = local["monthly_income_k"].ge(8.8)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_count", "monthly_income_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)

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

import sys

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")
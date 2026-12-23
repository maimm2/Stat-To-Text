import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of less than $12k."""
    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    mask = local["monthly_income_k"] < 12
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household in the table with a household size of 6."""
    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    mask = local["household_size"] == 6
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households in the table have a vehicle count of 2 or less."""
    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    mask = local["vehicle_count"] <= 2
    truth = bool(mask.sum() >= len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a household is in a rural region, then their rent is less than or equal to $2.8k."""
    needed = ["region", "rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    antecedent = local["region"].astype(str).str.strip().eq("Rural")
    consequent = local["rent_k"] <= 2.8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with a household size of 1 have a monthly income of less than $7k."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"] == 1
    consequent = local["monthly_income_k"] < 7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one household in the table with a utility cost greater than $200."""
    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    mask = local["utility_cost"] > 200
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No household in the table has a monthly income greater than $12k and a household size of 1."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    mask = (local["household_size"] == 1) & (local["monthly_income_k"] > 12)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most households in the table have a utility cost greater than $100."""
    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    mask = local["utility_cost"] > 100
    truth = bool(mask.sum() >= len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a household has a monthly income greater than $10k, then their household size is 4 or more."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["monthly_income_k"] > 10
    consequent = local["household_size"] >= 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with a vehicle count of 3 have a monthly income of $10k or more."""
    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"] == 3
    consequent = local["monthly_income_k"] >= 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household in the table with a rent of less than $2k."""
    needed = ["rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    mask = local["rent_k"] < 2
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No household in the table has a household size of 6 and a monthly income greater than $6k."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    mask = (local["household_size"] == 6) & (local["monthly_income_k"] > 6)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most households in the table have a household size of 4 or more."""
    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    mask = local["household_size"] >= 4
    truth = bool(mask.sum() >= len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a household is in an urban region, then their monthly income is greater than $3k."""
    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["region"].astype(str).str.strip().eq("Urban")
    consequent = local["monthly_income_k"] > 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All households with a utility cost of less than $100 have a household size of 5 or more."""
    needed = ["utility_cost", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["utility_cost", "household_size"])

    antecedent = local["utility_cost"] < 100
    consequent = local["household_size"] >= 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one household in the table with a vehicle count of 0."""
    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    mask = local["vehicle_count"] == 0
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No household in the table has a monthly income of less than $4k and a household size of 6."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    mask = (local["household_size"] == 6) & (local["monthly_income_k"] < 4)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most households in the table have a rent of less than $3k."""
    needed = ["rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    mask = local["rent_k"] < 3
    truth = bool(mask.sum() >= len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a household has a household size of 3, then their monthly income is greater than $4k."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"] == 3
    consequent = local["monthly_income_k"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All households with a monthly income of less than $4k have a household size of 4 or less."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["monthly_income_k"] < 4
    consequent = local["household_size"] <= 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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
    main("./GPT-3-Tables/table_14.csv")
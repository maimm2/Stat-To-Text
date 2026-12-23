import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All households in the table have a monthly income of less than $10,000."""
    needed = ["monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    truth = bool(local["monthly_income_k"].lt(10000).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['monthly_income_k'].lt(10000)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one household in the urban region with a household size of 1."""
    needed = ["region", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    truth = bool(local[(local["region"].eq("urban")) & (local["household_size"].eq(1))].any().any())

    if truth:
        expl = f"Found at least one household in the urban region with a household size of 1."
    else:
        expl = f"No households in the urban region have a household size of 1."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households in the table have a vehicle count of 3 or less."""
    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].le(3).mean() > 0.5)

    if truth:
        expl = f"Most households have a vehicle count of 3 or less."
    else:
        expl = f"Most households have a vehicle count of more than 3."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a household is in the rural region, then their rent is less than $2,000."""
    needed = ["region", "rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    antecedent = local["region"].eq("rural")
    consequent = local["rent_k"].lt(2000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All households with a household size of 6 have a monthly income of more than $3,000."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"].eq(6)
    consequent = local["monthly_income_k"].gt(3000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one household in the suburban region with a fiber internet connection."""
    needed = ["region", "internet_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = bool(local[(local["region"].eq("suburban")) & (local["internet_type"].eq("fiber"))].any().any())

    if truth:
        expl = f"Found at least one household in the suburban region with a fiber internet connection."
    else:
        expl = f"No households in the suburban region have a fiber internet connection."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No household in the table has a utility cost of more than $250."""
    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    truth = bool(local["utility_cost"].le(250).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['utility_cost'].le(250)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most households in the table have a utility cost of more than $80."""
    needed = ["utility_cost"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local = local.dropna(subset=["utility_cost"])

    truth = bool(local["utility_cost"].gt(80).mean() > 0.5)

    if truth:
        expl = f"Most households have a utility cost of more than $80."
    else:
        expl = f"Most households have a utility cost of $80 or less."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a household has a monthly income of more than $8,000, then they have a household size of 1 or 6."""
    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    antecedent = local["monthly_income_k"].gt(8000)
    consequent = local["household_size"].isin([1, 6])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with a vehicle count of 3 have a monthly income of more than $6,000."""
    needed = ["vehicle_count", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["vehicle_count", "monthly_income_k"])

    antecedent = local["vehicle_count"].eq(3)
    consequent = local["monthly_income_k"].gt(6000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one household in the urban region with a satellite internet connection."""
    needed = ["region", "internet_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = bool(local[(local["region"].eq("urban")) & (local["internet_type"].eq("satellite"))].any().any())

    if truth:
        expl = f"Found at least one household in the urban region with a satellite internet connection."
    else:
        expl = f"No households in the urban region have a satellite internet connection."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most households in the table have a rent of less than $2,500."""
    needed = ["rent_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rent_k"] = pd.to_numeric(local["rent_k"], errors="coerce")
    local = local.dropna(subset=["rent_k"])

    truth = bool(local["rent_k"].lt(2500).mean() > 0.5)

    if truth:
        expl = f"Most households have a rent of less than $2,500."
    else:
        expl = f"Most households have a rent of $2,500 or more."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a household is in the rural region, then their monthly income is less than $9,000."""
    needed = ["region", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k"])

    antecedent = local["region"].eq("rural")
    consequent = local["monthly_income_k"].lt(9000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households with a household size of 1 have a monthly income of more than $4,000."""
    needed = ["household_size", "monthly_income_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local = local.dropna(subset=["household_size", "monthly_income_k"])

    antecedent = local["household_size"].eq(1)
    consequent = local["monthly_income_k"].gt(4000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one household in the suburban region with a dsl internet connection."""
    needed = ["region", "internet_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = bool(local[(local["region"].eq("suburban")) & (local["internet_type"].eq("dsl"))].any().any())

    if truth:
        expl = f"Found at least one household in the suburban region with a dsl internet connection."
    else:
        expl = f"No households in the suburban region have a dsl internet connection."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No household in the table has a vehicle count of more than 3."""
    needed = ["vehicle_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["vehicle_count"] = pd.to_numeric(local["vehicle_count"], errors="coerce")
    local = local.dropna(subset=["vehicle_count"])

    truth = bool(local["vehicle_count"].le(3).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['vehicle_count'].le(3)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most households in the table have a household size of 1, 3, 4, 5, or 6."""
    needed = ["household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["household_size"])

    truth = bool(local["household_size"].isin([1, 3, 4, 5, 6]).mean() > 0.5)

    if truth:
        expl = f"Most households have a household size of 1, 3, 4, 5, or 6."
    else:
        expl = f"Most households have a household size other than 1, 3, 4, 5, or 6."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household has a utility cost of more than $150, then they have a household size of 5 or 6."""
    needed = ["utility_cost", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["utility_cost"] = pd.to_numeric(local["utility_cost"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["utility_cost", "household_size"])

    antecedent = local["utility_cost"].gt(150)
    consequent = local["household_size"].isin([5, 6])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with a monthly income of more than $9,000 have a household size of 1 or 6."""
    needed = ["monthly_income_k", "household_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_income_k"] = pd.to_numeric(local["monthly_income_k"], errors="coerce")
    local["household_size"] = pd.to_numeric(local["household_size"], errors="coerce")
    local = local.dropna(subset=["monthly_income_k", "household_size"])

    antecedent = local["monthly_income_k"].gt(9000)
    consequent = local["household_size"].isin([1, 6])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one household in the urban region with a cable internet connection."""
    needed = ["region", "internet_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = bool(local[(local["region"].eq("urban")) & (local["internet_type"].eq("cable"))].any().any())

    if truth:
        expl = f"Found at least one household in the urban region with a cable internet connection."
    else:
        expl = f"No households in the urban region have a cable internet connection."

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
    main("./GPT-3-Tables/table_64.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales greater than 100k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    viol = local[mask & ~(local["monthly_sales_k"] > 100)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the south region with customer satisfaction less than 4."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    viol = local[mask & (local["customer_satisfaction"] < 4)]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores with staff count greater than 15 have customer satisfaction less than 4.5."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    mask = (local["staff_count"] > 15)
    viol = local[mask & ~(local["customer_satisfaction"] < 4.5)]

    truth = bool(len(viol) <= len(local[mask]) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store is in the north region, then its average basket size is less than 52."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["avg_basket_size"] < 52

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has transactions less than 1600."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    viol = local[mask & (local["transactions"] < 1600)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores with monthly sales greater than 160k have staff count less than 18."""
    needed = ["monthly_sales_k", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "staff_count"])

    mask = (local["monthly_sales_k"] > 160)
    viol = local[mask & ~(local["staff_count"] < 18)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the west region with transactions greater than 2500."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    viol = local[mask & (local["transactions"] > 2500)]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most stores with customer satisfaction greater than 4.5 have staff count greater than 16."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    mask = (local["customer_satisfaction"] > 4.5)
    viol = local[mask & ~(local["staff_count"] > 16)]

    truth = bool(len(viol) <= len(local[mask]) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store is in the south region, then its monthly sales are less than 90k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["monthly_sales_k"] < 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with average basket size greater than 60 have staff count greater than 15."""
    needed = ["avg_basket_size", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size", "staff_count"])

    mask = (local["avg_basket_size"] > 60)
    viol = local[mask & ~(local["staff_count"] > 15)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the west region with customer satisfaction greater than 4.5."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    viol = local[mask & (local["customer_satisfaction"] > 4.5)]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No store in the north region has monthly sales greater than 170k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    viol = local[mask & (local["monthly_sales_k"] > 170)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most stores with transactions less than 1800 have customer satisfaction less than 4.5."""
    needed = ["transactions", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["transactions", "customer_satisfaction"])

    mask = (local["transactions"] < 1800)
    viol = local[mask & ~(local["customer_satisfaction"] < 4.5)]

    truth = bool(len(viol) <= len(local[mask]) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a store has staff count greater than 20, then its monthly sales are less than 170k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    antecedent = local["staff_count"] > 20
    consequent = local["monthly_sales_k"] < 170

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with customer satisfaction less than 4 have staff count less than 18."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    mask = (local["customer_satisfaction"] < 4)
    viol = local[mask & ~(local["staff_count"] < 18)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store in the east region with average basket size less than 50."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    viol = local[mask & (local["avg_basket_size"] < 50)]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most stores with monthly sales greater than 150k have transactions greater than 1600."""
    needed = ["monthly_sales_k", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "transactions"])

    mask = (local["monthly_sales_k"] > 150)
    viol = local[mask & ~(local["transactions"] > 1600)]

    truth = bool(len(viol) <= len(local[mask]) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store is in the west region, then its customer satisfaction is less than 4.7."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["customer_satisfaction"] < 4.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No store in the south region has staff count greater than 13."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    viol = local[mask & (local["staff_count"] > 13)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with transactions greater than 2500 have monthly sales greater than 150k."""
    needed = ["transactions", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["transactions", "monthly_sales_k"])

    mask = (local["transactions"] > 2500)
    viol = local[mask & ~(local["monthly_sales_k"] > 150)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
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
    main("./GPT-3-Tables/table_32.csv")
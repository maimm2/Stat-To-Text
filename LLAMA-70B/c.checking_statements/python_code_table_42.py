import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the east region have a staff count greater than 10."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    staff_count = local["staff_count"] > 10

    truth = bool(mask[~staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & ~staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with a monthly sales value greater than 150k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    sales = local["monthly_sales_k"] > 150

    truth = bool(mask[sales].any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[mask])} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores in the south region have a customer satisfaction rating greater than 4.7."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    satisfaction = local["customer_satisfaction"] > 4.7

    truth = bool((mask[satisfaction].sum() / mask.sum()) > 0.5)

    if truth:
        expl = f"Most applicable rows have a customer satisfaction rating greater than 4.7."
    else:
        preview = local[mask & ~satisfaction][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~satisfaction])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store is in the north region, then its monthly sales value is less than 100k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["monthly_sales_k"] < 100

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has a staff count less than 10."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    staff_count = local["staff_count"] < 10

    truth = bool(mask[staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores with a staff count greater than 20 have a customer satisfaction rating less than 4.0."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    mask = local["staff_count"] > 20
    satisfaction = local["customer_satisfaction"] < 4.0

    truth = bool(mask[~satisfaction].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & ~satisfaction][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~satisfaction])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the west region with an average basket size greater than 65."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    avg_basket_size = local["avg_basket_size"] > 65

    truth = bool(mask[avg_basket_size].any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[mask])} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most stores in the east region have a monthly sales value greater than 100k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    sales = local["monthly_sales_k"] > 100

    truth = bool((mask[sales].sum() / mask.sum()) > 0.5)

    if truth:
        expl = f"Most applicable rows have a monthly sales value greater than 100k."
    else:
        preview = local[mask & ~sales][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~sales])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store is in the south region, then its transactions are less than 2000."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["transactions"] < 2000

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with a customer satisfaction rating greater than 4.5 have a staff count greater than 10."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    mask = local["customer_satisfaction"] > 4.5
    staff_count = local["staff_count"] > 10

    truth = bool(mask[~staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & ~staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the east region with a monthly sales value greater than 120k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    sales = local["monthly_sales_k"] > 120

    truth = bool(mask[sales].any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[mask])} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No store in the west region has a customer satisfaction rating greater than 4.3."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    satisfaction = local["customer_satisfaction"] > 4.3

    truth = bool(mask[satisfaction].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & satisfaction][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & satisfaction])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All stores with an average basket size greater than 60 have a staff count greater than 10."""
    needed = ["avg_basket_size", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size", "staff_count"])

    mask = local["avg_basket_size"] > 60
    staff_count = local["staff_count"] > 10

    truth = bool(mask[~staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & ~staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the west region have a monthly sales value less than 120k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    sales = local["monthly_sales_k"] < 120

    truth = bool((mask[sales].sum() / mask.sum()) > 0.5)

    if truth:
        expl = f"Most applicable rows have a monthly sales value less than 120k."
    else:
        preview = local[mask & ~sales][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~sales])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store is in the east region, then its transactions are greater than 2500."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["transactions"] > 2500

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store in the south region with a staff count greater than 15."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    staff_count = local["staff_count"] > 15

    truth = bool(mask[staff_count].any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[mask])} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores with a customer satisfaction rating less than 4.0 have a staff count greater than 20."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    mask = local["customer_satisfaction"] < 4.0
    staff_count = local["staff_count"] > 20

    truth = bool(mask[~staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & ~staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No store in the north region has a staff count greater than 15."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    staff_count = local["staff_count"] > 15

    truth = bool(mask[staff_count].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = local[mask & staff_count][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & staff_count])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most stores in the east region have a customer satisfaction rating greater than 4.0."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    satisfaction = local["customer_satisfaction"] > 4.0

    truth = bool((mask[satisfaction].sum() / mask.sum()) > 0.5)

    if truth:
        expl = f"Most applicable rows have a customer satisfaction rating greater than 4.0."
    else:
        preview = local[mask & ~satisfaction][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~satisfaction])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store has a monthly sales value greater than 150k, then it is in the west region."""
    needed = ["monthly_sales_k", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["monthly_sales_k"] > 150
    consequent = local["region"].astype(str).str.strip().eq("west")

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
    main("./GPT-3-Tables/table_42.csv")
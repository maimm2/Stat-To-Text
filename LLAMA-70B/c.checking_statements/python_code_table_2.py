import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the north region have an average customer satisfaction rating of 4.2 or less."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].le(4.2).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['customer_satisfaction'].le(4.2)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with monthly sales over 160k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["monthly_sales_k"].gt(160).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores with staff counts over 20 have customer satisfaction ratings of 4.0 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    mask = (local["staff_count"].gt(20))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].ge(4.0).mean() >= 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['customer_satisfaction'].ge(4.0)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store is in the south region, then its average basket size is between 49 and 58."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["avg_basket_size"].between(49, 58, inclusive="both")

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has a staff count of less than 12."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(local["staff_count"].ge(12).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['staff_count'].ge(12)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores with monthly sales over 150k have an average basket size of 50 or more."""
    needed = ["monthly_sales_k", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "avg_basket_size"])

    antecedent = local["monthly_sales_k"].gt(150)
    consequent = local["avg_basket_size"].ge(50)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the north region with a customer satisfaction rating of 4.7."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].eq(4.7).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most stores with average basket sizes over 60 have staff counts of 12 or more."""
    needed = ["avg_basket_size", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size", "staff_count"])

    mask = (local["avg_basket_size"].gt(60))
    local = local[mask]

    truth = bool(local["staff_count"].ge(12).mean() >= 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['staff_count'].ge(12)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store has a staff count of 25 or more, then its monthly sales are over 140k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    antecedent = local["staff_count"].ge(25)
    consequent = local["monthly_sales_k"].gt(140)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores in the west region have an average customer satisfaction rating of 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].ge(4.0).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['customer_satisfaction'].ge(4.0)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the south region with a staff count of 22 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    local = local[mask]

    truth = bool(local["staff_count"].ge(22).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most stores with customer satisfaction ratings of 4.2 or higher have staff counts of 12 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    mask = (local["customer_satisfaction"].ge(4.2))
    local = local[mask]

    truth = bool(local["staff_count"].ge(12).mean() >= 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['staff_count'].ge(12)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store is in the east region, then its monthly sales are over 140k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["monthly_sales_k"].gt(140)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No store with a staff count of less than 10 has monthly sales over 150k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    mask = (local["staff_count"].lt(10))
    local = local[mask]

    truth = bool(local["monthly_sales_k"].le(150).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['monthly_sales_k'].le(150)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with average basket sizes of 50 or less have staff counts of 15 or more."""
    needed = ["avg_basket_size", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size", "staff_count"])

    antecedent = local["avg_basket_size"].le(50)
    consequent = local["staff_count"].ge(15)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store in the north region with a staff count of 17 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    local = local[mask]

    truth = bool(local["staff_count"].ge(17).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most stores with monthly sales over 120k have customer satisfaction ratings of 3.9 or higher."""
    needed = ["monthly_sales_k", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "customer_satisfaction"])

    mask = (local["monthly_sales_k"].gt(120))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].ge(3.9).mean() >= 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['customer_satisfaction'].ge(3.9)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store has a customer satisfaction rating of 4.7, then it is in the north or south region."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].eq(4.7)
    consequent = local["region"].astype(str).str.strip().isin(["north", "south"])

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All stores with staff counts of 12 or more have average basket sizes of 50 or more."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["staff_count", "avg_basket_size"])

    antecedent = local["staff_count"].ge(12)
    consequent = local["avg_basket_size"].ge(50)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one store in the west region with a staff count of 23 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["staff_count"].ge(23).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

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
    main("./GPT-3-Tables/table_2.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the east region have monthly sales greater than 100k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(local["monthly_sales_k"].gt(100).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['monthly_sales_k'].gt(100)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with customer satisfaction less than 4."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].lt(4).any())

    if truth:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'].lt(4)])} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local)} applicable rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores in the north region have staff counts less than 20."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("north"))
    local = local[mask]

    truth = bool(local["staff_count"].lt(20).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['staff_count'].lt(20)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store is in the south region, then its average basket size is less than 60."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["avg_basket_size"].lt(60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has a staff count greater than 25."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(~local["staff_count"].gt(25).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['staff_count'].gt(25)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores with customer satisfaction greater than 4.5 have monthly sales greater than 100k."""
    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "monthly_sales_k"])

    antecedent = local["customer_satisfaction"].gt(4.5)
    consequent = local["monthly_sales_k"].gt(100)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the west region with transactions less than 2000."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["transactions"].lt(2000).any())

    if truth:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['transactions'].lt(2000)])} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local)} applicable rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most stores in the east region have average basket sizes greater than 65."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(local["avg_basket_size"].gt(65).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['avg_basket_size'].gt(65)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store has a staff count greater than 20, then its customer satisfaction is greater than 4."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"].gt(20)
    consequent = local["customer_satisfaction"].gt(4)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with monthly sales less than 80k have transactions less than 2500."""
    needed = ["monthly_sales_k", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "transactions"])

    antecedent = local["monthly_sales_k"].lt(80)
    consequent = local["transactions"].lt(2500)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the south region with monthly sales greater than 150k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    local = local[mask]

    truth = bool(local["monthly_sales_k"].gt(150).any())

    if truth:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_sales_k'].gt(150)])} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local)} applicable rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No store in the west region has a staff count greater than 22."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(~local["staff_count"].gt(22).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['staff_count'].gt(22)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All stores with customer satisfaction less than 4 have monthly sales less than 120k."""
    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "monthly_sales_k"])

    antecedent = local["customer_satisfaction"].lt(4)
    consequent = local["monthly_sales_k"].lt(120)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the west region have average basket sizes less than 60."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    mask = (local["region"].astype(str).str.strip().eq("west"))
    local = local[mask]

    truth = bool(local["avg_basket_size"].lt(60).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['avg_basket_size'].lt(60)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store is in the north region, then its transactions are greater than 2500."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["transactions"].gt(2500)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store in the east region with customer satisfaction greater than 4.7."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(local["customer_satisfaction"].gt(4.7).any())

    if truth:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'].gt(4.7)])} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local)} applicable rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores with staff counts less than 15 have monthly sales less than 100k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    antecedent = local["staff_count"].lt(15)
    consequent = local["monthly_sales_k"].lt(100)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No store in the south region has a customer satisfaction less than 4.2."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    mask = (local["region"].astype(str).str.strip().eq("south"))
    local = local[mask]

    truth = bool(~local["customer_satisfaction"].lt(4.2).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'].lt(4.2)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most stores in the east region have staff counts less than 20."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["region"].astype(str).str.strip().eq("east"))
    local = local[mask]

    truth = bool(local["staff_count"].lt(20).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['staff_count'].lt(20)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store has monthly sales greater than 150k, then its customer satisfaction is greater than 4.3."""
    needed = ["monthly_sales_k", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "customer_satisfaction"])

    antecedent = local["monthly_sales_k"].gt(150)
    consequent = local["customer_satisfaction"].gt(4.3)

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
    main("./GPT-3-Tables/table_22.csv")
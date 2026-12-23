import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the north region have monthly sales less than 150k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    antecedent = region_norm.eq("north")
    consequent = local["monthly_sales_k"] < 150

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with customer satisfaction greater than 4.5."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("west")
    truth = bool((local[mask]["customer_satisfaction"] > 4.5).any())

    if truth:
        expl = f"Found at least one store in the west region with customer satisfaction greater than 4.5."
    else:
        expl = f"No stores in the west region have customer satisfaction greater than 4.5."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores with staff count greater than 20 have customer satisfaction greater than 4.3."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"] > 20
    consequent = local["customer_satisfaction"] > 4.3

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = len(viol) <= len(applicable) / 2

    if truth:
        expl = f"No more than half of the stores with staff count greater than 20 have customer satisfaction less than or equal to 4.3."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store is in the south region, then its average basket size is greater than 50."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    antecedent = region_norm.eq("south")
    consequent = local["avg_basket_size"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores in the south region have average basket size greater than 50."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has monthly sales greater than 150k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("east")
    truth = not (local[mask]["monthly_sales_k"] > 150).any()

    if truth:
        expl = f"No stores in the east region have monthly sales greater than 150k."
    else:
        preview = local[mask & (local["monthly_sales_k"] > 150)][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & (local['monthly_sales_k'] > 150)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores with transactions greater than 2500 have average basket size greater than 50."""
    needed = ["transactions", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["transactions", "avg_basket_size"])

    antecedent = local["transactions"] > 2500
    consequent = local["avg_basket_size"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with transactions greater than 2500 have average basket size greater than 50."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the west region with monthly sales greater than 170k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("west")
    truth = bool((local[mask]["monthly_sales_k"] > 170).any())

    if truth:
        expl = f"Found at least one store in the west region with monthly sales greater than 170k."
    else:
        expl = f"No stores in the west region have monthly sales greater than 170k."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most stores with customer satisfaction greater than 4.5 have staff count greater than 15."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    antecedent = local["customer_satisfaction"] > 4.5
    consequent = local["staff_count"] > 15

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = len(viol) <= len(applicable) / 2

    if truth:
        expl = f"No more than half of the stores with customer satisfaction greater than 4.5 have staff count less than or equal to 15."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store has monthly sales greater than 150k, then it is in the west region."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["monthly_sales_k"] > 150
    consequent = local["region"].astype(str).str.strip().str.lower().eq("west")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with monthly sales greater than 150k are in the west region."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with staff count less than 15 have customer satisfaction less than 4.5."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"] < 15
    consequent = local["customer_satisfaction"] < 4.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with staff count less than 15 have customer satisfaction less than 4.5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the north region with transactions greater than 2000."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("north")
    truth = bool((local[mask]["transactions"] > 2000).any())

    if truth:
        expl = f"Found at least one store in the north region with transactions greater than 2000."
    else:
        expl = f"No stores in the north region have transactions greater than 2000."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most stores with average basket size greater than 60 have monthly sales greater than 100k."""
    needed = ["avg_basket_size", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size", "monthly_sales_k"])

    antecedent = local["avg_basket_size"] > 60
    consequent = local["monthly_sales_k"] > 100

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = len(viol) <= len(applicable) / 2

    if truth:
        expl = f"No more than half of the stores with average basket size greater than 60 have monthly sales less than or equal to 100k."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store is in the east region, then its customer satisfaction is less than 4.5."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    antecedent = region_norm.eq("east")
    consequent = local["customer_satisfaction"] < 4.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores in the east region have customer satisfaction less than 4.5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No store in the south region has customer satisfaction less than 3.7."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("south")
    truth = not (local[mask]["customer_satisfaction"] < 3.7).any()

    if truth:
        expl = f"No stores in the south region have customer satisfaction less than 3.7."
    else:
        preview = local[mask & (local["customer_satisfaction"] < 3.7)][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & (local['customer_satisfaction'] < 3.7)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with monthly sales greater than 150k have transactions greater than 2000."""
    needed = ["monthly_sales_k", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "transactions"])

    antecedent = local["monthly_sales_k"] > 150
    consequent = local["transactions"] > 2000

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with monthly sales greater than 150k have transactions greater than 2000."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store in the west region with staff count greater than 20."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("west")
    truth = bool((local[mask]["staff_count"] > 20).any())

    if truth:
        expl = f"Found at least one store in the west region with staff count greater than 20."
    else:
        expl = f"No stores in the west region have staff count greater than 20."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most stores with customer satisfaction greater than 4.0 have monthly sales greater than 100k."""
    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "monthly_sales_k"])

    antecedent = local["customer_satisfaction"] > 4.0
    consequent = local["monthly_sales_k"] > 100

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = len(viol) <= len(applicable) / 2

    if truth:
        expl = f"No more than half of the stores with customer satisfaction greater than 4.0 have monthly sales less than or equal to 100k."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store has transactions greater than 2500, then its average basket size is greater than 50."""
    needed = ["transactions", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["transactions", "avg_basket_size"])

    antecedent = local["transactions"] > 2500
    consequent = local["avg_basket_size"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with transactions greater than 2500 have average basket size greater than 50."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All stores with staff count greater than 15 have monthly sales greater than 100k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    antecedent = local["staff_count"] > 15
    consequent = local["monthly_sales_k"] > 100

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. All stores with staff count greater than 15 have monthly sales greater than 100k."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one store in the north region with customer satisfaction greater than 4.5."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    region_norm = local["region"].astype(str).str.strip().str.lower()
    mask = region_norm.eq("north")
    truth = bool((local[mask]["customer_satisfaction"] > 4.5).any())

    if truth:
        expl = f"Found at least one store in the north region with customer satisfaction greater than 4.5."
    else:
        expl = f"No stores in the north region have customer satisfaction greater than 4.5."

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
    main("./GPT-3-Tables/table_82.csv")
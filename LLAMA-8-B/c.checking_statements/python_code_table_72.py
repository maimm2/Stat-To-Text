import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table have a customer satisfaction rating of 3.8 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.8).all())

    if truth:
        expl = f"All customer satisfaction ratings are 3.8 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 3.8][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] < 3.8])} customer satisfaction ratings less than 3.8. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with a staff count of 25 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().isin(["west"])
    consequent = local["staff_count"].ge(25)

    viol = local[antecedent & ~(consequent)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store in the west region with a staff count of 25 or more."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"No stores in the west region have a staff count of 25 or more. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores with a staff count of 10 or less, the monthly sales are less than $150k."""
    needed = ["staff_count", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["staff_count", "monthly_sales_k"])

    antecedent = local["staff_count"].le(10)
    consequent = local["monthly_sales_k"].lt(150)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 10 or less, the monthly sales are less than $150k."
    else:
        preview = viol[["staff_count", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 10 or less and monthly sales of $150k or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store has a customer satisfaction rating of 4.5 or higher, then it is located in the west or north region."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].ge(4.5)
    consequent = local["region"].astype(str).str.strip().isin(["west", "north"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.5 or higher, it is located in the west or north region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.5 or higher and not located in the west or north region. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most stores in the table have a customer satisfaction rating of 4.3 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.3).mean() >= 0.5)

    if truth:
        expl = f"Most stores have a customer satisfaction rating of 4.3 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.3][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most stores do not have a customer satisfaction rating of 4.3 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store with a staff count of 25 or more has a customer satisfaction rating of 3.8 or lower."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"].ge(25)
    consequent = local["customer_satisfaction"].ge(3.8)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores with a staff count of 25 or more have a customer satisfaction rating of 3.8 or lower."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 25 or more and a customer satisfaction rating of 3.8 or lower. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store is located in the south region, then its average basket size is greater than 59.9."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().isin(["south"])
    consequent = local["avg_basket_size"].gt(59.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores in the south region, its average basket size is greater than 59.9."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with an average basket size of 59.9 or less. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all stores with a customer satisfaction rating of 4.2 or lower, the average basket size is less than 56.2."""
    needed = ["customer_satisfaction", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "avg_basket_size"])

    antecedent = local["customer_satisfaction"].le(4.2)
    consequent = local["avg_basket_size"].lt(56.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.2 or lower, the average basket size is less than 56.2."
    else:
        preview = viol[["customer_satisfaction", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.2 or lower and an average basket size of 56.2 or more. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one store in the east region with a staff count of 23 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().isin(["east"])
    consequent = local["staff_count"].ge(23)

    viol = local[antecedent & ~(consequent)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store in the east region with a staff count of 23 or more."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"No stores in the east region have a staff count of 23 or more. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a store has a monthly sales of $150k or more, then it is located in the north or west region."""
    needed = ["monthly_sales_k", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["monthly_sales_k"].ge(150)
    consequent = local["region"].astype(str).str.strip().isin(["north", "west"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a monthly sales of $150k or more, it is located in the north or west region."
    else:
        preview = viol[["monthly_sales_k", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a monthly sales of $150k or more and not located in the north or west region. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores with a customer satisfaction rating of 4.6 have a staff count of 11 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    antecedent = local["customer_satisfaction"].eq(4.6)
    consequent = local["staff_count"].ge(11)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 4.6 have a staff count of 11 or more."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.6 and a staff count of 11 or less. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all stores with a staff count of 12 or less, the customer satisfaction rating is less than 4.5."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"].le(12)
    consequent = local["customer_satisfaction"].lt(4.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 12 or less, the customer satisfaction rating is less than 4.5."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 12 or less and a customer satisfaction rating of 4.5 or more. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most stores in the table have a staff count of 11 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(11).mean() >= 0.5)

    if truth:
        expl = f"Most stores have a staff count of 11 or more."
    else:
        preview = local[local["staff_count"] < 11][["staff_count"]].to_dict(orient="records")
        expl = f"Most stores do not have a staff count of 11 or more. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No store with a customer satisfaction rating of 4.1 or lower has a staff count of 23 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    antecedent = local["customer_satisfaction"].le(4.1)
    consequent = local["staff_count"].le(23)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores with a customer satisfaction rating of 4.1 or lower have a staff count of 23 or more."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.1 or lower and a staff count of 23 or more. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store is located in the west region, then its monthly sales are greater than $100k."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().isin(["west"])
    consequent = local["monthly_sales_k"].gt(100)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores in the west region, its monthly sales are greater than $100k."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the west region with monthly sales of $100k or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. For all stores with a monthly sales of $100k or less, the staff count is less than 12."""
    needed = ["monthly_sales_k", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "staff_count"])

    antecedent = local["monthly_sales_k"].le(100)
    consequent = local["staff_count"].lt(12)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a monthly sales of $100k or less, the staff count is less than 12."
    else:
        preview = viol[["monthly_sales_k", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a monthly sales of $100k or less and a staff count of 12 or more. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the north region with a customer satisfaction rating of 4.2 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().isin(["north"])
    consequent = local["customer_satisfaction"].ge(4.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store in the north region with a customer satisfaction rating of 4.2 or higher."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"No stores in the north region have a customer satisfaction rating of 4.2 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store has a staff count of 26 or more, then its customer satisfaction rating is 4.6 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    antecedent = local["staff_count"].ge(26)
    consequent = local["customer_satisfaction"].ge(4.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 26 or more, its customer satisfaction rating is 4.6 or higher."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 26 or more and a customer satisfaction rating of 4.6 or less. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all stores with a customer satisfaction rating of 4.4 or higher, the staff count is 11 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    antecedent = local["customer_satisfaction"].ge(4.4)
    consequent = local["staff_count"].ge(11)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.4 or higher, the staff count is 11 or more."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.4 or higher and a staff count of 11 or less. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most stores in the table have a customer satisfaction rating of 4.4 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.4).mean() >= 0.5)

    if truth:
        expl = f"Most stores have a customer satisfaction rating of 4.4 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.4][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most stores do not have a customer satisfaction rating of 4.4 or higher. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_72.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table have a customer satisfaction rating of 3.6 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.6).all())

    if truth:
        expl = f"All customer satisfaction ratings are 3.6 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 3.6][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] < 3.6])} stores with customer satisfaction ratings less than 3.6. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the west region with a staff count of 20 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["staff_count"].ge(20)

    viol = local[antecedent & ~(consequent)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store in the west region with a staff count of 20 or more."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"No stores in the west region have a staff count of 20 or more. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the north region, the average basket size is less than 65."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["avg_basket_size"] < 65

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores in the north region, the average basket size is less than 65."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the north region with average basket size 65 or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store has a staff count of 15 or less, then its customer satisfaction rating is 4.3 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["staff_count"].le(15)
    consequent = local["customer_satisfaction"].ge(4.3)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 15 or less, the customer satisfaction rating is 4.3 or higher."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 15 or less and customer satisfaction ratings less than 4.3. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most stores in the table have a monthly sales figure of 100k or more."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].ge(100).mode().values[0] == 1)

    if truth:
        expl = f"Most stores in the table have a monthly sales figure of 100k or more."
    else:
        preview = local[local["monthly_sales_k"] < 100][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_sales_k'] < 100])} stores with monthly sales figures less than 100k. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store in the table has a staff count of 25 or more and a customer satisfaction rating of 3.7 or less."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["staff_count"].ge(25)) & (local["customer_satisfaction"].le(3.7))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the table have a staff count of 25 or more and a customer satisfaction rating of 3.7 or less."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 25 or more and customer satisfaction ratings 3.7 or less. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store is located in the south region, then its average basket size is 64.2 or higher."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["avg_basket_size"].ge(64.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores in the south region, the average basket size is 64.2 or higher."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with average basket size less than 64.2. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the table with a customer satisfaction rating of 4.7."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.7).any())

    if truth:
        expl = f"There exists at least one store in the table with a customer satisfaction rating of 4.7."
    else:
        preview = local[local["customer_satisfaction"] < 4.7][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"No stores in the table have a customer satisfaction rating of 4.7. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores with a staff count of 20 or more, the average basket size is less than 65."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["staff_count"].ge(20)
    consequent = local["avg_basket_size"] < 65

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 20 or more, the average basket size is less than 65."
    else:
        preview = viol[["staff_count", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 20 or more and average basket size 65 or more. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a store has a customer satisfaction rating of 4.3 or higher, then its staff count is 15 or less."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"].ge(4.3)
    consequent = local["staff_count"].le(15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.3 or higher, the staff count is 15 or less."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.3 or higher and staff count more than 15. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores in the west region have a monthly sales figure of 110k or more."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["monthly_sales_k"].ge(110)

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores in the west region have a monthly sales figure of 110k or more."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the west region with monthly sales figures less than 110k. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one store in the table with a staff count of 14 or less."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].le(14).any())

    if truth:
        expl = f"There exists at least one store in the table with a staff count of 14 or less."
    else:
        preview = local[local["staff_count"] > 14][["staff_count"]].to_dict(orient="records")
        expl = f"No stores in the table have a staff count of 14 or less. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store has a customer satisfaction rating of 3.6 or less, then its staff count is 17 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"].le(3.6)
    consequent = local["staff_count"].ge(17)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 3.6 or less, the staff count is 17 or more."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 3.6 or less and staff count less than 17. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the table have a customer satisfaction rating of 4.5 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.5).mode().values[0] == 1)

    if truth:
        expl = f"Most stores in the table have a customer satisfaction rating of 4.5 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.5][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] < 4.5])} stores with customer satisfaction ratings less than 4.5. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No store in the table has a staff count of 20 or more and a customer satisfaction rating of 3.9 or less."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["staff_count"].ge(20)) & (local["customer_satisfaction"].le(3.9))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the table have a staff count of 20 or more and a customer satisfaction rating of 3.9 or less."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 20 or more and customer satisfaction ratings 3.9 or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a store is located in the north region, then its customer satisfaction rating is 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["customer_satisfaction"].ge(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores in the north region, the customer satisfaction rating is 4.0 or higher."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the north region with customer satisfaction ratings less than 4.0. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the table with a monthly sales figure of 170k or more."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].ge(170).any())

    if truth:
        expl = f"There exists at least one store in the table with a monthly sales figure of 170k or more."
    else:
        preview = local[local["monthly_sales_k"] < 170][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"No stores in the table have a monthly sales figure of 170k or more. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all stores with a customer satisfaction rating of 4.6 or higher, the staff count is 14 or less."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"].ge(4.6)
    consequent = local["staff_count"].le(14)

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.6 or higher, the staff count is 14 or less."
    else:
        preview = viol[["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.6 or higher and staff count more than 14. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a store has a staff count of 25 or more, then its customer satisfaction rating is 4.8 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["staff_count"].ge(25)
    consequent = local["customer_satisfaction"].ge(4.8)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"For all stores with a staff count of 25 or more, the customer satisfaction rating is 4.8 or higher."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 25 or more and customer satisfaction ratings less than 4.8. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores in the table have a staff count of 10 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(10).all())

    if truth:
        expl = f"All stores in the table have a staff count of 10 or more."
    else:
        preview = local[local["staff_count"] < 10][["staff_count"]].to_dict(orient="records")
        expl = f"Found {len(local[local['staff_count'] < 10])} stores with staff count less than 10. Violating rows: {preview}."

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

if __name__ == "__main__":
    import sys
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_92.csv")
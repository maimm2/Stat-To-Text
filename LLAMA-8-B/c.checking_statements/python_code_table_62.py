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
    """2. There exists at least one store in the west region with a staff count of 15 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["staff_count"].ge(15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the west region have a staff count of 15 or more."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the west region with a staff count less than 15. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores with a staff count of 15 or more, the average basket size is less than 65."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["staff_count", "avg_basket_size"])

    antecedent = local["staff_count"].ge(15)
    consequent = local["avg_basket_size"].lt(65)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a staff count of 15 or more have an average basket size less than 65."
    else:
        preview = viol[["staff_count", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 15 or more and an average basket size of 65 or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store has a customer satisfaction rating of 4.0 or higher, then it is located in the east or west region."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].ge(4.0)
    consequent = local["region"].astype(str).str.strip().isin(["east", "west"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 4.0 or higher are located in the east or west region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.0 or higher and not located in the east or west region. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most stores in the table have a monthly sales figure of less than $150 million."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].lt(150).mode().iloc[0])

    if truth:
        expl = f"Most stores have a monthly sales figure of less than $150 million."
    else:
        preview = local[local["monthly_sales_k"] >= 150][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Most stores have a monthly sales figure of $150 million or more. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store in the table has a staff count of 10 or less."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].gt(10).all())

    if truth:
        expl = f"No stores have a staff count of 10 or less."
    else:
        preview = local[local["staff_count"] <= 10][["staff_count"]].to_dict(orient="records")
        expl = f"Found {len(local[local['staff_count'] <= 10])} stores with a staff count of 10 or less. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store is located in the south or north region, then its average basket size is less than 60."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().isin(["south", "north"])
    consequent = local["avg_basket_size"].lt(60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores in the south or north region have an average basket size less than 60."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south or north region with an average basket size of 60 or more. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the table with a customer satisfaction rating of 4.2."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.2).any())

    if truth:
        expl = f"There exists at least one store with a customer satisfaction rating of 4.2."
    else:
        expl = f"No stores have a customer satisfaction rating of 4.2."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores with a customer satisfaction rating of 4.0 or higher, the monthly sales figure is greater than $100 million."""
    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "monthly_sales_k"])

    antecedent = local["customer_satisfaction"].ge(4.0)
    consequent = local["monthly_sales_k"].gt(100)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 4.0 or higher have a monthly sales figure greater than $100 million."
    else:
        preview = viol[["customer_satisfaction", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.0 or higher and a monthly sales figure of $100 million or less. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a store has a staff count of 20 or more, then it is located in the south or north region."""
    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"].ge(20)
    consequent = local["region"].astype(str).str.strip().isin(["south", "north"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a staff count of 20 or more are located in the south or north region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 20 or more and not located in the south or north region. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores in the table have a transactions count of 1500 or more."""
    needed = ["transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    truth = bool(local["transactions"].ge(1500).all())

    if truth:
        expl = f"All stores have a transactions count of 1500 or more."
    else:
        preview = local[local["transactions"] < 1500][["transactions"]].to_dict(orient="records")
        expl = f"Found {len(local[local['transactions'] < 1500])} stores with a transactions count of 1500 or less. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one store in the east region with a customer satisfaction rating of 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["customer_satisfaction"].ge(4.0)

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the east region have a customer satisfaction rating of 4.0 or higher."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the east region with a customer satisfaction rating of 4.0 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store has a customer satisfaction rating of 3.7 or higher, then its monthly sales figure is greater than $80 million."""
    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "monthly_sales_k"])

    antecedent = local["customer_satisfaction"].ge(3.7)
    consequent = local["monthly_sales_k"].gt(80)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 3.7 or higher have a monthly sales figure greater than $80 million."
    else:
        preview = viol[["customer_satisfaction", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 3.7 or higher and a monthly sales figure of $80 million or less. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the table have a customer satisfaction rating of 3.8 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.8).mode().iloc[0])

    if truth:
        expl = f"Most stores have a customer satisfaction rating of 3.8 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 3.8][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most stores have a customer satisfaction rating of 3.8 or lower. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No store in the table has a customer satisfaction rating of 3.5 or lower."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].gt(3.5).all())

    if truth:
        expl = f"No stores have a customer satisfaction rating of 3.5 or lower."
    else:
        preview = local[local["customer_satisfaction"] <= 3.5][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] <= 3.5])} stores with a customer satisfaction rating of 3.5 or lower. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a store is located in the west region, then its monthly sales figure is greater than $100 million."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["monthly_sales_k"].gt(100)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores in the west region have a monthly sales figure greater than $100 million."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the west region with a monthly sales figure of $100 million or less. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the table with a staff count of 25 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(25).any())

    if truth:
        expl = f"There exists at least one store with a staff count of 25 or more."
    else:
        expl = f"No stores have a staff count of 25 or more."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all stores with a customer satisfaction rating of 4.1 or higher, the average basket size is less than 60."""
    needed = ["customer_satisfaction", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "avg_basket_size"])

    antecedent = local["customer_satisfaction"].ge(4.1)
    consequent = local["avg_basket_size"].lt(60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 4.1 or higher have an average basket size less than 60."
    else:
        preview = viol[["customer_satisfaction", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.1 or higher and an average basket size of 60 or more. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a store has a customer satisfaction rating of 3.9 or higher, then its transactions count is 2000 or more."""
    needed = ["customer_satisfaction", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "transactions"])

    antecedent = local["customer_satisfaction"].ge(3.9)
    consequent = local["transactions"].ge(2000)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a customer satisfaction rating of 3.9 or higher have a transactions count of 2000 or more."
    else:
        preview = viol[["customer_satisfaction", "transactions"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 3.9 or higher and a transactions count of 2000 or less. Violating rows: {preview}."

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
        (20, stmt_1),
    ]

    for num, func in checks:
        truth, explanation = func(df)
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_62.csv")
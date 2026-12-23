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
    """2. There exists at least one store in the south region with monthly sales of 171.8 thousand."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["monthly_sales_k"].ge(171.8)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the south region have monthly sales of 171.8 thousand or more."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with monthly sales less than 171.8 thousand. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the table, if the region is south, then the average basket size is less than 65.5."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["avg_basket_size"].lt(65.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the south region have an average basket size of 65.5 or more."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with an average basket size of 65.5 or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores in the table have a staff count of 17 or less."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].le(17).mean() > 0.5)

    if truth:
        expl = f"Most stores have a staff count of 17 or less."
    else:
        preview = local[local["staff_count"] > 17][["staff_count"]].to_dict(orient="records")
        expl = f"Most stores have a staff count greater than 17. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the table has a customer satisfaction rating of 3.5 or less."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].gt(3.5).all())

    if truth:
        expl = f"No stores have a customer satisfaction rating of 3.5 or less."
    else:
        preview = local[local["customer_satisfaction"] <= 3.5][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] <= 3.5])} stores with customer satisfaction ratings of 3.5 or less. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store is located in the east region, then its customer satisfaction rating is 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["customer_satisfaction"].ge(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the east region have a customer satisfaction rating of 4.0 or less."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the east region with a customer satisfaction rating of 4.0 or less. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores in the table have a transactions count of 1609 or more."""
    needed = ["transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    truth = bool(local["transactions"].ge(1609).all())

    if truth:
        expl = f"All stores have a transactions count of 1609 or more."
    else:
        preview = local[local["transactions"] < 1609][["transactions"]].to_dict(orient="records")
        expl = f"Found {len(local[local['transactions'] < 1609])} stores with a transactions count of less than 1609. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the west region with a staff count of 18."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["staff_count"].ge(18)

    viol = local[antecedent & consequent]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store in the west region with a staff count of 18."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"No stores in the west region have a staff count of 18. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores in the table, if the average basket size is 65.1 or more, then the region is south."""
    needed = ["avg_basket_size", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["avg_basket_size"].ge(65.1)
    consequent = local["region"].astype(str).str.strip().eq("south")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores have an average basket size of 65.1 or more and are not in the south region."
    else:
        preview = viol[["avg_basket_size", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with an average basket size of 65.1 or more and not in the south region. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most stores in the table have a monthly sales figure of 146.4 thousand or more."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].ge(146.4).mean() > 0.5)

    if truth:
        expl = f"Most stores have a monthly sales figure of 146.4 thousand or more."
    else:
        preview = local[local["monthly_sales_k"] < 146.4][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Most stores have a monthly sales figure less than 146.4 thousand. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is located in the north region, then its customer satisfaction rating is 4.2 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["customer_satisfaction"].ge(4.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the north region have a customer satisfaction rating of 4.2 or less."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the north region with a customer satisfaction rating of 4.2 or less. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every store in the table has a customer satisfaction rating of 3.8 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.8).all())

    if truth:
        expl = f"All stores have a customer satisfaction rating of 3.8 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 3.8][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] < 3.8])} stores with customer satisfaction ratings less than 3.8. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all stores in the table, if the staff count is 17 or less, then the region is south."""
    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"].le(17)
    consequent = local["region"].astype(str).str.strip().eq("south")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores have a staff count of 17 or less and are not in the south region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 17 or less and not in the south region. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store in the table with a customer satisfaction rating of 4.5."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    viol = local[local["customer_satisfaction"].ge(4.5)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store with a customer satisfaction rating of 4.5."
    else:
        preview = viol[["customer_satisfaction"]].to_dict(orient="records")
        expl = f"No stores have a customer satisfaction rating of 4.5. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store has a customer satisfaction rating of 4.0, then its region is south."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].eq(4.0)
    consequent = local["region"].astype(str).str.strip().eq("south")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores with a customer satisfaction rating of 4.0 are not in the south region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.0 and not in the south region. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All stores in the table have a transactions count of 2553 or more."""
    needed = ["transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    truth = bool(local["transactions"].ge(2553).all())

    if truth:
        expl = f"All stores have a transactions count of 2553 or more."
    else:
        preview = local[local["transactions"] < 2553][["transactions"]].to_dict(orient="records")
        expl = f"Found {len(local[local['transactions'] < 2553])} stores with a transactions count of less than 2553. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the table with a staff count of 26."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    viol = local[local["staff_count"].ge(26)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists at least one store with a staff count of 26."
    else:
        preview = viol[["staff_count"]].to_dict(orient="records")
        expl = f"No stores have a staff count of 26. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all stores in the table, if the region is east, then the customer satisfaction rating is 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["customer_satisfaction"].ge(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the east region have a customer satisfaction rating of 4.0 or less."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the east region with a customer satisfaction rating of 4.0 or less. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most stores in the table have a monthly sales figure of 129.0 thousand or less."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].le(129.0).mean() > 0.5)

    if truth:
        expl = f"Most stores have a monthly sales figure of 129.0 thousand or less."
    else:
        preview = local[local["monthly_sales_k"] > 129.0][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Most stores have a monthly sales figure greater than 129.0 thousand. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store is located in the south region, then its customer satisfaction rating is 4.0 or higher."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["customer_satisfaction"].ge(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the south region have a customer satisfaction rating of 4.0 or less."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with a customer satisfaction rating of 4.0 or less. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_52.csv")
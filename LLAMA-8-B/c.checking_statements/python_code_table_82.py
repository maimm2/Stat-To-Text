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
    """2. There exists at least one store in the south region with a customer satisfaction rating of 4.5."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    south = local[local["region"].astype(str).str.strip().eq("south")]
    truth = bool((south["customer_satisfaction"].ge(4.5)).any())

    if truth:
        expl = f"There exists at least one store in the south region with a customer satisfaction rating of 4.5."
    else:
        expl = f"No store in the south region has a customer satisfaction rating of 4.5."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores with a staff count of 13 or more, the average basket size is 54.0 or higher."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["staff_count", "avg_basket_size"])

    truth = bool((local["staff_count"].ge(13)) & (local["avg_basket_size"].ge(54.0)).all())

    if truth:
        expl = f"For all stores with a staff count of 13 or more, the average basket size is 54.0 or higher."
    else:
        preview = local[(local["staff_count"] < 13) | (local["avg_basket_size"] < 54.0)][["staff_count", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['staff_count'] < 13) | (local['avg_basket_size'] < 54.0)])} stores with a staff count of 13 or more and an average basket size less than 54.0. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores in the table have a monthly sales figure of 133.2 or higher."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local["monthly_sales_k"].ge(133.2).mode().eq(True).all())

    if truth:
        expl = f"Most stores in the table have a monthly sales figure of 133.2 or higher."
    else:
        preview = local[local["monthly_sales_k"] < 133.2][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Most stores in the table do not have a monthly sales figure of 133.2 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the table has a customer satisfaction rating of 3.0 or lower."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.0).all())

    if truth:
        expl = f"No store in the table has a customer satisfaction rating of 3.0 or lower."
    else:
        preview = local[local["customer_satisfaction"] < 3.0][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] < 3.0])} stores with customer satisfaction ratings less than 3.0. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store is located in the north region, then its average basket size is 50.9 or higher."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["avg_basket_size"].ge(50.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores with a staff count of 10 or less have a customer satisfaction rating of 4.0 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    truth = bool((local["staff_count"].le(10)) & (local["customer_satisfaction"].ge(4.0)).all())

    if truth:
        expl = f"All stores with a staff count of 10 or less have a customer satisfaction rating of 4.0 or higher."
    else:
        preview = local[(local["staff_count"] > 10) | (local["customer_satisfaction"] < 4.0)][["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['staff_count'] > 10) | (local['customer_satisfaction'] < 4.0)])} stores with a staff count of 10 or less and a customer satisfaction rating less than 4.0. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the west region with a customer satisfaction rating of 4.3."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    west = local[local["region"].astype(str).str.strip().eq("west")]
    truth = bool((west["customer_satisfaction"].ge(4.3)).any())

    if truth:
        expl = f"There exists at least one store in the west region with a customer satisfaction rating of 4.3."
    else:
        expl = f"No store in the west region has a customer satisfaction rating of 4.3."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores with a monthly sales figure of 160.4 or higher, the staff count is 24 or higher."""
    needed = ["monthly_sales_k", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "staff_count"])

    truth = bool((local["monthly_sales_k"].ge(160.4)) & (local["staff_count"].ge(24)).all())

    if truth:
        expl = f"For all stores with a monthly sales figure of 160.4 or higher, the staff count is 24 or higher."
    else:
        preview = local[(local["monthly_sales_k"] < 160.4) | (local["staff_count"] < 24)][["monthly_sales_k", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_sales_k'] < 160.4) | (local['staff_count'] < 24)])} stores with a monthly sales figure of 160.4 or higher and a staff count less than 24. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most stores in the table have a customer satisfaction rating of 4.0 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.0).mode().eq(True).all())

    if truth:
        expl = f"Most stores in the table have a customer satisfaction rating of 4.0 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.0][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most stores in the table do not have a customer satisfaction rating of 4.0 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is located in the east region, then its customer satisfaction rating is 4.0 or higher."""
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
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every store with a staff count of 14 or more has a customer satisfaction rating of 4.0."""
    needed = ["staff_count", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["staff_count", "customer_satisfaction"])

    truth = bool((local["staff_count"].ge(14)) & (local["customer_satisfaction"].ge(4.0)).all())

    if truth:
        expl = f"Every store with a staff count of 14 or more has a customer satisfaction rating of 4.0."
    else:
        preview = local[(local["staff_count"] < 14) | (local["customer_satisfaction"] < 4.0)][["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['staff_count'] < 14) | (local['customer_satisfaction'] < 4.0)])} stores with a staff count of 14 or more and a customer satisfaction rating less than 4.0. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all stores with a customer satisfaction rating of 4.5, the region is either north or south."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool((local["customer_satisfaction"].eq(4.5)) & (local["region"].astype(str).str.strip().isin(["north", "south"])).all())

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.5, the region is either north or south."
    else:
        preview = local[(local["customer_satisfaction"] != 4.5) | (~local["region"].astype(str).str.strip().isin(["north", "south"]))][["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['customer_satisfaction'] != 4.5) | (~local['region'].astype(str).str.strip().isin(['north', 'south']))])} stores with a customer satisfaction rating of 4.5 and a region not in north or south. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store in the south region with a staff count of 26 or higher."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    south = local[local["region"].astype(str).str.strip().eq("south")]
    truth = bool((south["staff_count"].ge(26)).any())

    if truth:
        expl = f"There exists at least one store in the south region with a staff count of 26 or higher."
    else:
        expl = f"No store in the south region has a staff count of 26 or higher."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store has a customer satisfaction rating of 4.3, then its region is either west or south."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].ge(4.3)
    consequent = local["region"].astype(str).str.strip().isin(["west", "south"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All stores with a monthly sales figure of 122.4 or higher have a staff count of 14 or higher."""
    needed = ["monthly_sales_k", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k", "staff_count"])

    truth = bool((local["monthly_sales_k"].ge(122.4)) & (local["staff_count"].ge(14)).all())

    if truth:
        expl = f"All stores with a monthly sales figure of 122.4 or higher have a staff count of 14 or higher."
    else:
        preview = local[(local["monthly_sales_k"] < 122.4) | (local["staff_count"] < 14)][["monthly_sales_k", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['monthly_sales_k'] < 122.4) | (local['staff_count'] < 14)])} stores with a monthly sales figure of 122.4 or higher and a staff count less than 14. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most stores in the table have a staff count of 13 or higher."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(13).mode().eq(True).all())

    if truth:
        expl = f"Most stores in the table have a staff count of 13 or higher."
    else:
        preview = local[local["staff_count"] < 13][["staff_count"]].to_dict(orient="records")
        expl = f"Most stores in the table do not have a staff count of 13 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No store in the table has a customer satisfaction rating of 4.8 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].le(4.8).all())

    if truth:
        expl = f"No store in the table has a customer satisfaction rating of 4.8 or higher."
    else:
        preview = local[local["customer_satisfaction"] > 4.8][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[local['customer_satisfaction'] > 4.8])} stores with customer satisfaction ratings higher than 4.8. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a store is located in the west region, then its average basket size is 49.2 or higher."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["avg_basket_size"].ge(49.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all stores with a customer satisfaction rating of 4.0, the region is either north or west."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool((local["customer_satisfaction"].eq(4.0)) & (local["region"].astype(str).str.strip().isin(["north", "west"])).all())

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.0, the region is either north or west."
    else:
        preview = local[(local["customer_satisfaction"] != 4.0) | (~local["region"].astype(str).str.strip().isin(["north", "west"]))][["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['customer_satisfaction'] != 4.0) | (~local['region'].astype(str).str.strip().isin(['north', 'west']))])} stores with a customer satisfaction rating of 4.0 and a region not in north or west. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)

    # Do not check for a global expected column list.
    # Each statement function should define its own needed columns.
    # If a required column is missing, that statement should return False with an explanation.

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_82.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table are located in one of the following regions: west, south, north, or east."""
    needed = ["region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["region"])

    truth = local["region"].isin(["west", "south", "north", "east"]).all()

    if truth:
        expl = f"All stores are located in one of the following regions: west, south, north, or east."
    else:
        preview = local[["region"]].to_dict(orient="records")
        expl = f"Found stores not located in one of the following regions: west, south, north, or east. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the table with monthly sales of $146.9."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = local["monthly_sales_k"].eq(146.9).any()

    if truth:
        expl = f"There exists at least one store with monthly sales of $146.9."
    else:
        expl = f"No store has monthly sales of $146.9."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the table, if the region is west, then the average basket size is greater than 50."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].eq("west")
    consequent = local["avg_basket_size"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores in the table have a staff count of 15 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = local["staff_count"].ge(15).mean() > 0.5

    if truth:
        expl = f"Most stores have a staff count of 15 or more."
    else:
        expl = f"Most stores do not have a staff count of 15 or more."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No stores in the table have a customer satisfaction rating of 5.0."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = local["customer_satisfaction"].eq(5.0).any()

    if truth:
        expl = f"No store has a customer satisfaction rating of 5.0."
    else:
        expl = f"There exists a store with a customer satisfaction rating of 5.0."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store is located in the west region, then its monthly sales are greater than $100."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].eq("west")
    consequent = local["monthly_sales_k"] > 100

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores in the table have a staff count of 11 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = local["staff_count"].ge(11).all()

    if truth:
        expl = f"All stores have a staff count of 11 or more."
    else:
        preview = local[["staff_count"]].to_dict(orientation="records")
        expl = f"Found stores not having a staff count of 11 or more. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the table with a customer satisfaction rating of 4.8."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = local["customer_satisfaction"].eq(4.8).any()

    if truth:
        expl = f"There exists at least one store with a customer satisfaction rating of 4.8."
    else:
        expl = f"No store has a customer satisfaction rating of 4.8."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores in the table, if the staff count is 15 or more, then the average basket size is greater than 52."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["staff_count"].ge(15)
    consequent = local["avg_basket_size"] > 52

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["staff_count", "avg_basket_size"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most stores in the table have a customer satisfaction rating of 4.0 or more."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = local["customer_satisfaction"].ge(4.0).mean() > 0.5

    if truth:
        expl = f"Most stores have a customer satisfaction rating of 4.0 or more."
    else:
        expl = f"Most stores do not have a customer satisfaction rating of 4.0 or more."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is located in the south region, then its monthly sales are less than $150."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"].eq("south")
    consequent = local["monthly_sales_k"] < 150

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All stores in the table have a region of either west, south, north, or east."""
    needed = ["region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["region"])

    truth = local["region"].isin(["west", "south", "north", "east"]).all()

    if truth:
        expl = f"All stores have a region of either west, south, north, or east."
    else:
        preview = local[["region"]].to_dict(orientation="records")
        expl = f"Found stores not having a region of either west, south, north, or east. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one store in the table with a staff count of 22."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = local["staff_count"].eq(22).any()

    if truth:
        expl = f"There exists at least one store with a staff count of 22."
    else:
        expl = f"No store has a staff count of 22."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all stores in the table, if the average basket size is greater than 60, then the staff count is 17 or more."""
    needed = ["avg_basket_size", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["avg_basket_size"] > 60
    consequent = local["staff_count"].ge(17)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["avg_basket_size", "staff_count"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No stores in the table have a customer satisfaction rating of 3.5 or less."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = local["customer_satisfaction"].le(3.5).any()

    if truth:
        expl = f"No store has a customer satisfaction rating of 3.5 or less."
    else:
        expl = f"There exists a store with a customer satisfaction rating of 3.5 or less."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a store is located in the west region, then its transactions are greater than 1600."""
    needed = ["region", "transactions"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=["transactions"])

    antecedent = local["region"].eq("west")
    consequent = local["transactions"] > 1600

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "transactions"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores in the table have a customer satisfaction rating of 3.6 or more."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = local["customer_satisfaction"].ge(3.6).all()

    if truth:
        expl = f"All stores have a customer satisfaction rating of 3.6 or more."
    else:
        preview = local[["customer_satisfaction"]].to_dict(orientation="records")
        expl = f"Found stores not having a customer satisfaction rating of 3.6 or more. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one store in the table with a monthly sales of $168.6."""
    needed = ["monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = local["monthly_sales_k"].eq(168.6).any()

    if truth:
        expl = f"There exists at least one store with a monthly sales of $168.6."
    else:
        expl = f"No store has a monthly sales of $168.6."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all stores in the table, if the staff count is 20 or more, then the average basket size is greater than 65."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["staff_count"].ge(20)
    consequent = local["avg_basket_size"] > 65

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["staff_count", "avg_basket_size"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most stores in the table have a region of either west or south."""
    needed = ["region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["region"] = local["region"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["region"])

    truth = local["region"].isin(["west", "south"]).mean() > 0.5

    if truth:
        expl = f"Most stores have a region of either west or south."
    else:
        expl = f"Most stores do not have a region of either west or south."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_32.csv")
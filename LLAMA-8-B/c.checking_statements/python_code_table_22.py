import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table have a customer satisfaction rating greater than 3.5."""

    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"] > 3.5).all()

    if truth:
        expl = f"All customer satisfaction ratings are greater than 3.5."
    else:
        preview = local[local["customer_satisfaction"] <= 3.5].to_dict(orient="records")
        expl = f"Some customer satisfaction ratings are not greater than 3.5. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the east region with a staff count of 25."""

    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["staff_count"] == 25

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No stores in the east region have a staff count of 25."
    else:
        preview = viol[["region", "staff_count"]].to_dict(orient="records")
        expl = f"Found stores in the east region with a staff count of 25. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the north region, the average basket size is less than 67."""

    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["avg_basket_size"] < 67

    truth = bool((local[antecedent]["avg_basket_size"] < 67).all())

    if truth:
        expl = f"All average basket sizes in the north region are less than 67."
    else:
        preview = local[(local[antecedent]["avg_basket_size"] >= 67)][["region", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Some average basket sizes in the north region are not less than 67. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store has a staff count of 16, then it is located in the north region."""

    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"] == 16
    consequent = local["region"].astype(str).str.strip().eq("north")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a staff count of 16 are located in the north region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Some stores with a staff count of 16 are not located in the north region. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most stores in the table have a customer satisfaction rating greater than 4."""

    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"] > 4).all()

    if truth:
        expl = f"Most customer satisfaction ratings are greater than 4."
    else:
        preview = local[local["customer_satisfaction"] <= 4].to_dict(orient="records")
        expl = f"Some customer satisfaction ratings are not greater than 4. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store in the table has a staff count of 1."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"] != 1).all()

    if truth:
        expl = f"No stores have a staff count of 1."
    else:
        preview = local[local["staff_count"] == 1].to_dict(orient="records")
        expl = f"Some stores have a staff count of 1. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. For all stores with a customer satisfaction rating of 4.8, the monthly sales are greater than 150."""

    needed = ["customer_satisfaction", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"] == 4.8
    consequent = local["monthly_sales_k"] > 150

    truth = bool((local[antecedent]["monthly_sales_k"] > 150).all())

    if truth:
        expl = f"All monthly sales for stores with a customer satisfaction rating of 4.8 are greater than 150."
    else:
        preview = local[(local[antecedent]["monthly_sales_k"] <= 150)][["customer_satisfaction", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Some monthly sales for stores with a customer satisfaction rating of 4.8 are not greater than 150. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the west region with a staff count of 11."""

    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["staff_count"] == 11

    viol = local[antecedent & consequent]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists a store in the west region with a staff count of 11."
    else:
        expl = f"No stores in the west region have a staff count of 11."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store has a staff count of 12, then it is located in the east or west region."""

    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"] == 12
    consequent = local["region"].astype(str).str.strip().isin(["east", "west"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a staff count of 12 are located in the east or west region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Some stores with a staff count of 12 are not located in the east or west region. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores in the table have a staff count greater than 10."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"] > 10).all()

    if truth:
        expl = f"All staff counts are greater than 10."
    else:
        preview = local[local["staff_count"] <= 10].to_dict(orient="records")
        expl = f"Some staff counts are not greater than 10. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one store in the south region with a customer satisfaction rating of 4.4."""

    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["customer_satisfaction"] == 4.4

    viol = local[antecedent & consequent]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists a store in the south region with a customer satisfaction rating of 4.4."
    else:
        expl = f"No stores in the south region have a customer satisfaction rating of 4.4."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all stores with a customer satisfaction rating of 4.5, the average basket size is less than 67."""

    needed = ["customer_satisfaction", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"] == 4.5
    consequent = local["avg_basket_size"] < 67

    truth = bool((local[antecedent]["avg_basket_size"] < 67).all())

    if truth:
        expl = f"All average basket sizes for stores with a customer satisfaction rating of 4.5 are less than 67."
    else:
        preview = local[(local[antecedent]["avg_basket_size"] >= 67)][["customer_satisfaction", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Some average basket sizes for stores with a customer satisfaction rating of 4.5 are not less than 67. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store has a staff count of 22, then it is located in the west or south region."""

    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"] == 22
    consequent = local["region"].astype(str).str.strip().isin(["west", "south"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All stores with a staff count of 22 are located in the west or south region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Some stores with a staff count of 22 are not located in the west or south region. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the table have a customer satisfaction rating of 4.5."""

    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"] == 4.5).all()

    if truth:
        expl = f"Most customer satisfaction ratings are 4.5."
    else:
        preview = local[local["customer_satisfaction"] != 4.5].to_dict(orient="records")
        expl = f"Some customer satisfaction ratings are not 4.5. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No store in the table has a customer satisfaction rating of 3.7."""

    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"] != 3.7).all()

    if truth:
        expl = f"No stores have a customer satisfaction rating of 3.7."
    else:
        preview = local[local["customer_satisfaction"] == 3.7].to_dict(orient="records")
        expl = f"Some stores have a customer satisfaction rating of 3.7. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. For all stores in the east region, the monthly sales are greater than 120."""

    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["monthly_sales_k"] > 120

    truth = bool((local[antecedent]["monthly_sales_k"] > 120).all())

    if truth:
        expl = f"All monthly sales for stores in the east region are greater than 120."
    else:
        preview = local[(local[antecedent]["monthly_sales_k"] <= 120)][["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Some monthly sales for stores in the east region are not greater than 120. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the north region with a staff count of 12."""

    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["region"].astype(str).str.strip().eq("north")
    consequent = local["staff_count"] == 12

    viol = local[antecedent & consequent]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists a store in the north region with a staff count of 12."
    else:
        expl = f"No stores in the north region have a staff count of 12."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store has a customer satisfaction rating of 4.8, then the average basket size is greater than 67."""

    needed = ["customer_satisfaction", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["customer_satisfaction"] == 4.8
    consequent = local["avg_basket_size"] > 67

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All average basket sizes for stores with a customer satisfaction rating of 4.8 are greater than 67."
    else:
        preview = viol[["customer_satisfaction", "avg_basket_size"]].to_dict(orient="records")
        expl = f"Some average basket sizes for stores with a customer satisfaction rating of 4.8 are not greater than 67. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All stores in the table have a customer satisfaction rating greater than 3.8."""

    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"] > 3.8).all()

    if truth:
        expl = f"All customer satisfaction ratings are greater than 3.8."
    else:
        preview = local[local["customer_satisfaction"] <= 3.8].to_dict(orient="records")
        expl = f"Some customer satisfaction ratings are not greater than 3.8. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one store in the west region with a customer satisfaction rating of 4.1."""

    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["customer_satisfaction"] == 4.1

    viol = local[antecedent & consequent]

    truth = bool(not viol.empty)

    if truth:
        expl = f"There exists a store in the west region with a customer satisfaction rating of 4.1."
    else:
        expl = f"No stores in the west region have a customer satisfaction rating of 4.1."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_22.csv")
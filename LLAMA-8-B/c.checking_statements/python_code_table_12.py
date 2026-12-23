import pandas as pd
import sys

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table have a customer satisfaction rating of 3.7 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(3.7).all())

    if truth:
        expl = f"All customer satisfaction ratings are 3.7 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 3.7][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Some customer satisfaction ratings are less than 3.7. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the north region with a staff count of 18 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local[(local["region"] == "north") & (local["staff_count"].ge(18))].any())

    if truth:
        expl = f"There exists at least one store in the north region with a staff count of 18 or more."
    else:
        expl = f"No store in the north region has a staff count of 18 or more."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the south region, the average basket size is less than 57.5."""
    needed = ["region", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    truth = bool(local[local["region"] == "south"]["avg_basket_size"].lt(57.5).all())

    if truth:
        expl = f"For all stores in the south region, the average basket size is less than 57.5."
    else:
        preview = local[(local["region"] == "south") & (local["avg_basket_size"].ge(57.5))][["avg_basket_size"]].to_dict(orient="records")
        expl = f"Some stores in the south region have an average basket size of 57.5 or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a store has a staff count of 25 or more, then it is located in the east or west region."""
    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"].ge(25)
    consequent = local["region"].isin(["east", "west"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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

    truth = bool(local["customer_satisfaction"].ge(4.3).value_counts().index[0] > len(local) / 2)

    if truth:
        expl = f"Most customer satisfaction ratings are 4.3 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.3][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most customer satisfaction ratings are less than 4.3. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store with a staff count of 11 or less is located in the north region."""
    needed = ["staff_count", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["staff_count"].le(11)
    consequent = local["region"] != "north"

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store has a customer satisfaction rating of 4.6, then it is located in the east or north region."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].eq(4.6)
    consequent = local["region"].isin(["east", "north"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores in the west region have a monthly sales amount of $131.4 or more."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    truth = bool(local[local["region"] == "west"]["monthly_sales_k"].ge(131.4).all())

    if truth:
        expl = f"All stores in the west region have a monthly sales amount of $131.4 or more."
    else:
        preview = local[(local["region"] == "west") & (local["monthly_sales_k"] < 131.4)][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Some stores in the west region have a monthly sales amount of less than $131.4. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one store in the south region with a customer satisfaction rating of 3.8."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local[(local["region"] == "south") & (local["customer_satisfaction"].ge(3.8))].any())

    if truth:
        expl = f"There exists at least one store in the south region with a customer satisfaction rating of 3.8."
    else:
        expl = f"No store in the south region has a customer satisfaction rating of 3.8."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all stores with a staff count of 24 or more, the average basket size is less than 62.2."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    truth = bool(local[local["staff_count"].ge(24)]["avg_basket_size"].lt(62.2).all())

    if truth:
        expl = f"For all stores with a staff count of 24 or more, the average basket size is less than 62.2."
    else:
        preview = local[(local["staff_count"].ge(24)) & (local["avg_basket_size"].ge(62.2))][["avg_basket_size"]].to_dict(orient="records")
        expl = f"Some stores with a staff count of 24 or more have an average basket size of 62.2 or more. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is located in the north region, then its monthly sales amount is less than $146.7."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"] == "north"
    consequent = local["monthly_sales_k"].lt(146.7)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every store in the table has a customer satisfaction rating of 4.0 or higher."""
    needed = ["customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local["customer_satisfaction"].ge(4.0).all())

    if truth:
        expl = f"Every store has a customer satisfaction rating of 4.0 or higher."
    else:
        preview = local[local["customer_satisfaction"] < 4.0][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Some stores have a customer satisfaction rating of less than 4.0. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all stores with a customer satisfaction rating of 4.5, the staff count is 14 or more."""
    needed = ["customer_satisfaction", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction", "staff_count"])

    truth = bool(local[local["customer_satisfaction"].eq(4.5)]["staff_count"].ge(14).all())

    if truth:
        expl = f"For all stores with a customer satisfaction rating of 4.5, the staff count is 14 or more."
    else:
        preview = local[(local["customer_satisfaction"].eq(4.5)) & (local["staff_count"].lt(14))][["customer_satisfaction", "staff_count"]].to_dict(orient="records")
        expl = f"Some stores with a customer satisfaction rating of 4.5 have a staff count of less than 14. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores in the table have a staff count of 18 or more."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(18).value_counts().index[0] > len(local) / 2)

    if truth:
        expl = f"Most stores have a staff count of 18 or more."
    else:
        preview = local[local["staff_count"] < 18][["staff_count"]].to_dict(orient="records")
        expl = f"Most stores have a staff count of less than 18. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No store with a customer satisfaction rating of 4.2 is located in the south region."""
    needed = ["customer_satisfaction", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    antecedent = local["customer_satisfaction"].eq(4.2)
    consequent = local["region"] != "south"

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a store has a monthly sales amount of $149.5 or more, then it is located in the west or east region."""
    needed = ["monthly_sales_k", "region"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["monthly_sales_k"].ge(149.5)
    consequent = local["region"].isin(["west", "east"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["monthly_sales_k", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores in the east region have a staff count of 24 or more."""
    needed = ["region", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local[local["region"] == "east"]["staff_count"].ge(24).all())

    if truth:
        expl = f"All stores in the east region have a staff count of 24 or more."
    else:
        preview = local[(local["region"] == "east") & (local["staff_count"] < 24)][["staff_count"]].to_dict(orient="records")
        expl = f"Some stores in the east region have a staff count of less than 24. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one store in the north region with a customer satisfaction rating of 4.3."""
    needed = ["region", "customer_satisfaction"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=["customer_satisfaction"])

    truth = bool(local[(local["region"] == "north") & (local["customer_satisfaction"].ge(4.3))].any())

    if truth:
        expl = f"There exists at least one store in the north region with a customer satisfaction rating of 4.3."
    else:
        expl = f"No store in the north region has a customer satisfaction rating of 4.3."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all stores with a staff count of 21 or more, the average basket size is less than 62.9."""
    needed = ["staff_count", "avg_basket_size"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=["avg_basket_size"])

    truth = bool(local[local["staff_count"].ge(21)]["avg_basket_size"].lt(62.9).all())

    if truth:
        expl = f"For all stores with a staff count of 21 or more, the average basket size is less than 62.9."
    else:
        preview = local[(local["staff_count"].ge(21)) & (local["avg_basket_size"].ge(62.9))][["avg_basket_size"]].to_dict(orient="records")
        expl = f"Some stores with a staff count of 21 or more have an average basket size of 62.9 or more. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store is located in the south region, then its monthly sales amount is less than $138.5."""
    needed = ["region", "monthly_sales_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=["monthly_sales_k"])

    antecedent = local["region"] == "south"
    consequent = local["monthly_sales_k"].lt(138.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_12.csv")
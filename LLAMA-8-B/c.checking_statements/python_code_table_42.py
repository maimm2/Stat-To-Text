import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the table have a customer satisfaction rating of 3.6 or higher."""
    needed = ["customer_satisfaction"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    truth = bool(local["customer_satisfaction"].ge(3.6).all())
    if truth:
        expl = f"All customer satisfaction ratings are 3.6 or higher."
    else:
        preview = local[~local["customer_satisfaction"].ge(3.6)][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['customer_satisfaction'].ge(3.6]))} stores with customer satisfaction ratings less than 3.6. Violating rows: {preview}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the south region with monthly sales of 129.7 thousand."""
    needed = ["region", "monthly_sales_k"]
    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["region"].astype(str).str.strip().eq("south")
    consequent = local["monthly_sales_k"].ge(129.7)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores in the south region have monthly sales of 129.7 thousand or higher."
    else:
        preview = viol[["region", "monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores in the south region with monthly sales less than 129.7 thousand. Violating rows: {preview}."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all stores in the table, if the staff count is 11, then the customer satisfaction rating is 4.5 or higher."""
    needed = ["staff_count", "customer_satisfaction"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["staff_count"].eq(11)
    consequent = local["customer_satisfaction"].ge(4.5)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a staff count of 11 and a customer satisfaction rating less than 4.5."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 11 and a customer satisfaction rating less than 4.5. Violating rows: {preview}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores in the table have an average basket size of 60 or higher."""
    needed = ["avg_basket_size"]
    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["avg_basket_size"].ge(60).mode().values[0])
    if truth:
        expl = f"Most stores have an average basket size of 60 or higher."
    else:
        preview = local[~local["avg_basket_size"].ge(60)][["avg_basket_size"]].to_dict(orient="records")
        expl = f"Most stores have an average basket size less than 60. Violating rows: {preview}."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No stores in the table have a staff count of 10 and a customer satisfaction rating of 4.0."""
    needed = ["staff_count", "customer_satisfaction"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = (local["staff_count"].eq(10)) & (local["customer_satisfaction"].eq(4.0))
    viol = local[antecedent]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a staff count of 10 and a customer satisfaction rating of 4.0."
    else:
        preview = viol[["staff_count", "customer_satisfaction"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 10 and a customer satisfaction rating of 4.0. Violating rows: {preview}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store has a customer satisfaction rating of 4.8, then it is located in the south or east region."""
    needed = ["customer_satisfaction", "region"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["customer_satisfaction"].eq(4.8)
    consequent = local["region"].astype(str).str.strip().isin(["south", "east"])
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a customer satisfaction rating of 4.8 and are not located in the south or east region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.8 and not located in the south or east region. Violating rows: {preview}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores in the table have a transactions count of 1805 or higher."""
    needed = ["transactions"]
    local = df.copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["transactions"].ge(1805).all())
    if truth:
        expl = f"All stores have a transactions count of 1805 or higher."
    else:
        preview = local[~local["transactions"].ge(1805)][["transactions"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['transactions'].ge(1805)])} stores with a transactions count less than 1805. Violating rows: {preview}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the west region with a monthly sales of 103.5 thousand."""
    needed = ["region", "monthly_sales_k"]
    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["monthly_sales_k"].ge(103.5)
    viol = local[antecedent & consequent]
    truth = bool(not viol.empty)
    if truth:
        expl = f"There exists at least one store in the west region with a monthly sales of 103.5 thousand."
    else:
        expl = f"No stores in the west region have a monthly sales of 103.5 thousand or higher."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all stores in the table, if the average basket size is 65 or higher, then the staff count is 20 or higher."""
    needed = ["avg_basket_size", "staff_count"]
    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["avg_basket_size"].ge(65)
    consequent = local["staff_count"].ge(20)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have an average basket size of 65 or higher and a staff count less than 20."
    else:
        preview = viol[["avg_basket_size", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with an average basket size of 65 or higher and a staff count less than 20. Violating rows: {preview}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most stores in the table have a customer satisfaction rating of 4.0 or higher."""
    needed = ["customer_satisfaction"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["customer_satisfaction"].ge(4.0).mode().values[0])
    if truth:
        expl = f"Most stores have a customer satisfaction rating of 4.0 or higher."
    else:
        preview = local[~local["customer_satisfaction"].ge(4.0)][["customer_satisfaction"]].to_dict(orient="records")
        expl = f"Most stores have a customer satisfaction rating less than 4.0. Violating rows: {preview}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store has a staff count of 26, then it is located in the east region."""
    needed = ["staff_count", "region"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["staff_count"].eq(26)
    consequent = local["region"].astype(str).str.strip().eq("east")
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a staff count of 26 and are not located in the east region."
    else:
        preview = viol[["staff_count", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a staff count of 26 and not located in the east region. Violating rows: {preview}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every store in the table has a monthly sales of 82.4 thousand or higher."""
    needed = ["monthly_sales_k"]
    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["monthly_sales_k"].ge(82.4).all())
    if truth:
        expl = f"All stores have a monthly sales of 82.4 thousand or higher."
    else:
        preview = local[~local["monthly_sales_k"].ge(82.4)][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['monthly_sales_k'].ge(82.4)])} stores with a monthly sales less than 82.4 thousand. Violating rows: {preview}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all stores in the table, if the customer satisfaction rating is 4.5, then the region is south or east."""
    needed = ["customer_satisfaction", "region"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["customer_satisfaction"].eq(4.5)
    consequent = local["region"].astype(str).str.strip().isin(["south", "east"])
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a customer satisfaction rating of 4.5 and are not located in the south or east region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.5 and not located in the south or east region. Violating rows: {preview}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store in the east region with a staff count of 21."""
    needed = ["region", "staff_count"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["region"].astype(str).str.strip().eq("east")
    consequent = local["staff_count"].ge(21)
    viol = local[antecedent & consequent]
    truth = bool(not viol.empty)
    if truth:
        expl = f"There exists at least one store in the east region with a staff count of 21."
    else:
        expl = f"No stores in the east region have a staff count of 21 or higher."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store has a monthly sales of 130.1 thousand, then it is located in the east region."""
    needed = ["monthly_sales_k", "region"]
    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["monthly_sales_k"].eq(130.1)
    consequent = local["region"].astype(str).str.strip().eq("east")
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a monthly sales of 130.1 thousand and are not located in the east region."
    else:
        preview = viol[["monthly_sales_k", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a monthly sales of 130.1 thousand and not located in the east region. Violating rows: {preview}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All stores in the table have a transactions count of 1618 or higher."""
    needed = ["transactions"]
    local = df.copy()
    local["transactions"] = pd.to_numeric(local["transactions"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["transactions"].ge(1618).all())
    if truth:
        expl = f"All stores have a transactions count of 1618 or higher."
    else:
        preview = local[~local["transactions"].ge(1618)][["transactions"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['transactions'].ge(1618)])} stores with a transactions count less than 1618. Violating rows: {preview}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store in the west region with a customer satisfaction rating of 3.6."""
    needed = ["region", "customer_satisfaction"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["region"].astype(str).str.strip().eq("west")
    consequent = local["customer_satisfaction"].ge(3.6)
    viol = local[antecedent & consequent]
    truth = bool(not viol.empty)
    if truth:
        expl = f"There exists at least one store in the west region with a customer satisfaction rating of 3.6 or higher."
    else:
        expl = f"No stores in the west region have a customer satisfaction rating of 3.6 or higher."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all stores in the table, if the average basket size is 53.9 or lower, then the staff count is 15 or lower."""
    needed = ["avg_basket_size", "staff_count"]
    local = df.copy()
    local["avg_basket_size"] = pd.to_numeric(local["avg_basket_size"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["avg_basket_size"].le(53.9)
    consequent = local["staff_count"].le(15)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have an average basket size of 53.9 or lower and a staff count higher than 15."
    else:
        preview = viol[["avg_basket_size", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with an average basket size of 53.9 or lower and a staff count higher than 15. Violating rows: {preview}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most stores in the table have a monthly sales of 100 thousand or higher."""
    needed = ["monthly_sales_k"]
    local = df.copy()
    local["monthly_sales_k"] = pd.to_numeric(local["monthly_sales_k"], errors="coerce")
    local = local.dropna(subset=needed)
    truth = bool(local["monthly_sales_k"].ge(100).mode().values[0])
    if truth:
        expl = f"Most stores have a monthly sales of 100 thousand or higher."
    else:
        preview = local[~local["monthly_sales_k"].ge(100)][["monthly_sales_k"]].to_dict(orient="records")
        expl = f"Most stores have a monthly sales less than 100 thousand. Violating rows: {preview}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store has a customer satisfaction rating of 4.3, then it is located in the west region."""
    needed = ["customer_satisfaction", "region"]
    local = df.copy()
    local["customer_satisfaction"] = pd.to_numeric(local["customer_satisfaction"], errors="coerce")
    local = local.dropna(subset=needed)
    antecedent = local["customer_satisfaction"].eq(4.3)
    consequent = local["region"].astype(str).str.strip().eq("west")
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No stores have a customer satisfaction rating of 4.3 and are not located in the west region."
    else:
        preview = viol[["customer_satisfaction", "region"]].to_dict(orient="records")
        expl = f"Found {len(viol)} stores with a customer satisfaction rating of 4.3 and not located in the west region. Violating rows: {preview}."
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_42.csv")
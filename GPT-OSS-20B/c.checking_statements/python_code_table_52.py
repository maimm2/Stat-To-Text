import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the south have monthly_sales_k greater than 80."""
    south = df[df["region"] == "south"]
    condition = south["monthly_sales_k"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have monthly_sales_k > 80."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south stores violate the rule (monthly_sales_k: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All stores in the east have customer_satisfaction of at least 3.6."""
    east = df[df["region"] == "east"]
    condition = east["customer_satisfaction"] >= 3.6
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have customer_satisfaction >= 3.6."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east stores violate the rule (customer_satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All stores with staff_count of 26 have monthly_sales_k above 120."""
    staff26 = df[df["staff_count"] == 26]
    condition = staff26["monthly_sales_k"] > 120
    truth = condition.all()
    if truth:
        expl = f"All {len(staff26)} stores with staff_count 26 have monthly_sales_k > 120."
    else:
        viol = staff26[~condition]
        expl = f"{len(viol)} stores with staff_count 26 violate the rule (monthly_sales_k: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All stores with monthly_sales_k above 150 have transactions above 1500."""
    high_sales = df[df["monthly_sales_k"] > 150]
    condition = high_sales["transactions"] > 1500
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with monthly_sales_k > 150 have transactions > 1500."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} stores with monthly_sales_k > 150 violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All stores in the west have avg_basket_size between 58 and 65."""
    west = df[df["region"] == "west"]
    condition = west["avg_basket_size"].between(58, 65, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have avg_basket_size between 58 and 65."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west stores violate the rule (avg_basket_size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All stores in the north have staff_count of at least 16."""
    north = df[df["region"] == "north"]
    condition = north["staff_count"] >= 16
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have staff_count >= 16."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate the rule (staff_count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores with staff_count less than 12 have customer_satisfaction of at least 4.0."""
    low_staff = df[df["staff_count"] < 12]
    condition = low_staff["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(low_staff)} stores with staff_count < 12 have customer_satisfaction >= 4.0."
    else:
        viol = low_staff[~condition]
        expl = f"{len(viol)} stores with staff_count < 12 violate the rule (customer_satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores with monthly_sales_k above 170 have staff_count less than 20."""
    high_sales = df[df["monthly_sales_k"] > 170]
    condition = high_sales["staff_count"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with monthly_sales_k > 170 have staff_count < 20."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} stores with monthly_sales_k > 170 violate the rule (staff_count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores with monthly_sales_k above 170 have customer_satisfaction of 4.0 or higher."""
    high_sales = df[df["monthly_sales_k"] > 170]
    condition = high_sales["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with monthly_sales_k > 170 have customer_satisfaction >= 4.0."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} stores with monthly_sales_k > 170 violate the rule (customer_satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with monthly_sales_k above 170 have transactions above 2500."""
    high_sales = df[df["monthly_sales_k"] > 170]
    condition = high_sales["transactions"] > 2500
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with monthly_sales_k > 170 have transactions > 2500."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} stores with monthly_sales_k > 170 violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores have transactions above 1500."""
    condition = df["transactions"] > 1500
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} stores have transactions > 1500."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} stores violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most stores have staff_count of 20 or fewer."""
    condition = df["staff_count"] <= 20
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of stores have staff_count <= 20."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of stores have staff_count <= 20."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most stores have avg_basket_size between 55 and 65."""
    condition = df["avg_basket_size"].between(55, 65, inclusive="both")
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of stores have avg_basket_size between 55 and 65."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of stores have avg_basket_size between 55 and 65."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most stores have monthly_sales_k above 100."""
    condition = df["monthly_sales_k"] > 100
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of stores have monthly_sales_k > 100."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of stores have monthly_sales_k > 100."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one store with customer_satisfaction of 4.7."""
    exists = (df["customer_satisfaction"] == 4.7).any()
    if exists:
        expl = "At least one store has customer_satisfaction 4.7."
    else:
        expl = "No store has customer_satisfaction 4.7."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store with staff_count of 25."""
    exists = (df["staff_count"] == 25).any()
    if exists:
        expl = "At least one store has staff_count 25."
    else:
        expl = "No store has staff_count 25."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store with avg_basket_size below 55."""
    exists = (df["avg_basket_size"] < 55).any()
    if exists:
        expl = "At least one store has avg_basket_size < 55."
    else:
        expl = "No store has avg_basket_size < 55."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. No store has monthly_sales_k below 70."""
    condition = df["monthly_sales_k"] >= 70
    truth = condition.all()
    if truth:
        expl = "All stores have monthly_sales_k >= 70."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} stores have monthly_sales_k < 70 (values: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a store has staff_count of 11, then its customer_satisfaction is at least 4.0."""
    staff11 = df[df["staff_count"] == 11]
    if staff11.empty:
        truth = True
        expl = "No store has staff_count 11, so the conditional holds vacuously."
    else:
        condition = staff11["customer_satisfaction"] >= 4.0
        truth = condition.all()
        if truth:
            expl = f"All {len(staff11)} stores with staff_count 11 have customer_satisfaction >= 4.0."
        else:
            viol = staff11[~condition]
            expl = f"{len(viol)} stores with staff_count 11 violate the rule (customer_satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store has staff_count greater than 20, then its monthly_sales_k is above 90."""
    high_staff = df[df["staff_count"] > 20]
    if high_staff.empty:
        truth = True
        expl = "No store has staff_count > 20, so the conditional holds vacuously."
    else:
        condition = high_staff["monthly_sales_k"] > 90
        truth = condition.all()
        if truth:
            expl = f"All {len(high_staff)} stores with staff_count > 20 have monthly_sales_k > 90."
        else:
            viol = high_staff[~condition]
            expl = f"{len(viol)} stores with staff_count > 20 violate the rule (monthly_sales_k: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_52.csv")

    # Convert numeric columns safely.
    for col in df.columns:
        if col != "region":
            df[col] = pd.to_numeric(df[col], errors="coerce")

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
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
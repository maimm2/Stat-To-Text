import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales greater than 100k."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have sales > 100k."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All stores in the north region have avg_basket_size above 49.0."""
    north = df[df["region"] == "north"]
    condition = north["avg_basket_size"] > 49
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have avg_basket_size > 49."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one store with staff_count greater than 25."""
    exists = (df["staff_count"] > 25).any()
    truth = exists
    if truth:
        count = df[df["staff_count"] > 25].shape[0]
        expl = f"{count} store(s) have staff_count > 25."
    else:
        expl = "No store has staff_count > 25."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores have customer_satisfaction above 4.0."""
    total = len(df)
    above = (df["customer_satisfaction"] > 4).sum()
    proportion = above / total if total > 0 else 0
    truth = proportion > 0.5
    expl = f"{proportion*100:.1f}% of stores have customer_satisfaction > 4."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store in the east region has monthly sales below 150k."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] >= 150
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have sales >= 150k."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) have sales < 150k."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store has transactions over 2000, then its avg_basket_size is at least 48.0."""
    over = df[df["transactions"] > 2000]
    condition = over["avg_basket_size"] >= 48
    truth = condition.all()
    if truth:
        expl = f"All {len(over)} stores with transactions > 2000 have avg_basket_size >= 48."
    else:
        viol = over[~condition]
        expl = f"{len(viol)} store(s) with transactions > 2000 violate the rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores with staff_count less than 15 have avg_basket_size above 48.0."""
    low_staff = df[df["staff_count"] < 15]
    condition = low_staff["avg_basket_size"] > 48
    truth = condition.all()
    if truth:
        expl = f"All {len(low_staff)} stores with staff_count < 15 have avg_basket_size > 48."
    else:
        viol = low_staff[~condition]
        expl = f"{len(viol)} store(s) with staff_count < 15 violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store with monthly sales exactly 170.2."""
    exists = (df["monthly_sales_k"] == 170.2).any()
    truth = exists
    if truth:
        count = df[df["monthly_sales_k"] == 170.2].shape[0]
        expl = f"{count} store(s) have monthly_sales_k exactly 170.2."
    else:
        expl = "No store has monthly_sales_k exactly 170.2."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores in the south region have monthly sales less than 100k."""
    south = df[df["region"] == "south"]
    condition = south["monthly_sales_k"] < 100
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have sales < 100k."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) violate the rule."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The store with the highest avg_basket_size has a staff_count greater than 15."""
    idx = df["avg_basket_size"].idxmax()
    staff = df.loc[idx, "staff_count"]
    truth = staff > 15
    if truth:
        expl = f"Store {df.loc[idx, 'store_id']} has staff_count {staff} > 15."
    else:
        expl = f"Store {df.loc[idx, 'store_id']} has staff_count {staff} <= 15."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores with monthly sales above 140k have staff_count at least 15."""
    high_sales = df[df["monthly_sales_k"] > 140]
    condition = high_sales["staff_count"] >= 15
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with sales > 140k have staff_count >= 15."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} store(s) with sales > 140k violate the rule."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No store in the west region has customer_satisfaction below 3.5."""
    west = df[df["region"] == "west"]
    condition = west["customer_satisfaction"] >= 3.5
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have customer_satisfaction >= 3.5."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) have customer_satisfaction < 3.5."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one store with avg_basket_size above 65.0."""
    exists = (df["avg_basket_size"] > 65).any()
    truth = exists
    if truth:
        count = df[df["avg_basket_size"] > 65].shape[0]
        expl = f"{count} store(s) have avg_basket_size > 65."
    else:
        expl = "No store has avg_basket_size > 65."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All stores with transactions less than 1700 have avg_basket_size above 48.0."""
    low_trans = df[df["transactions"] < 1700]
    condition = low_trans["avg_basket_size"] > 48
    truth = condition.all()
    if truth:
        expl = f"All {len(low_trans)} stores with transactions < 1700 have avg_basket_size > 48."
    else:
        viol = low_trans[~condition]
        expl = f"{len(viol)} store(s) with transactions < 1700 violate the rule."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The average monthly sales of stores in the north region is greater than 120k."""
    north = df[df["region"] == "north"]
    mean_sales = north["monthly_sales_k"].mean()
    truth = mean_sales > 120
    expl = f"Average monthly sales in north: {mean_sales:.2f}k."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The average customer_satisfaction of stores in the west region is greater than 4.0."""
    west = df[df["region"] == "west"]
    mean_cs = west["customer_satisfaction"].mean()
    truth = mean_cs > 4
    expl = f"Average customer_satisfaction in west: {mean_cs:.2f}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one store with staff_count exactly 20."""
    exists = (df["staff_count"] == 20).any()
    truth = exists
    if truth:
        count = df[df["staff_count"] == 20].shape[0]
        expl = f"{count} store(s) have staff_count exactly 20."
    else:
        expl = "No store has staff_count exactly 20."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All stores with avg_basket_size below 55.0 have monthly sales less than 150k."""
    low_basket = df[df["avg_basket_size"] < 55]
    condition = low_basket["monthly_sales_k"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(low_basket)} stores with avg_basket_size < 55 have sales < 150k."
    else:
        viol = low_basket[~condition]
        expl = f"{len(viol)} store(s) with avg_basket_size < 55 violate the rule."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The store with the lowest customer_satisfaction has staff_count greater than 10."""
    idx = df["customer_satisfaction"].idxmin()
    staff = df.loc[idx, "staff_count"]
    truth = staff > 10
    if truth:
        expl = f"Store {df.loc[idx, 'store_id']} has staff_count {staff} > 10."
    else:
        expl = f"Store {df.loc[idx, 'store_id']} has staff_count {staff} <= 10."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores in the east region have customer_satisfaction above 4.0."""
    east = df[df["region"] == "east"]
    condition = east["customer_satisfaction"] > 4
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have customer_satisfaction > 4."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) have customer_satisfaction <= 4."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_92.csv")

    numeric_cols = ["monthly_sales_k", "transactions", "avg_basket_size", "staff_count", "customer_satisfaction"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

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
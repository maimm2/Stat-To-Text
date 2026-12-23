import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All east stores have monthly sales of at least 119.0k."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] >= 119.0
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores meet the threshold."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store with customer satisfaction of 4.8."""
    cond = df["customer_satisfaction"] == 4.8
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} store(s) with satisfaction 4.8."
    else:
        expl = "No store has satisfaction exactly 4.8."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores have an average basket size greater than 55."""
    condition = df["avg_basket_size"] > 55
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of stores exceed 55 (threshold >50%)."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No west store has customer satisfaction less than 3.7."""
    west = df[df["region"] == "west"]
    condition = west["customer_satisfaction"] < 3.7
    truth = not condition.any()
    if truth:
        expl = "No west store violates the rule."
    else:
        viol = west[condition]
        expl = f"{len(viol)} west store(s) violate (satisfaction: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a store has monthly sales over 150k, then its customer satisfaction is at least 4.3."""
    high_sales = df[df["monthly_sales_k"] > 150]
    condition = high_sales["customer_satisfaction"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} high‑sales stores satisfy satisfaction ≥4.3."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()}, satisfaction: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store has staff count of 25 or more, then its monthly sales exceed 140k."""
    staff25 = df[df["staff_count"] >= 25]
    condition = staff25["monthly_sales_k"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(staff25)} stores with ≥25 staff exceed 140k sales."
    else:
        viol = staff25[~condition]
        expl = f"{len(viol)} store(s) violate (staff: {viol['staff_count'].tolist()}, sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one store in the south region with monthly sales above 160k."""
    cond = (df["region"] == "south") & (df["monthly_sales_k"] > 160)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} south store(s) with sales >160k."
    else:
        expl = "No south store exceeds 160k sales."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores with customer satisfaction of 4.8 have an average basket size above 67."""
    cs48 = df[df["customer_satisfaction"] == 4.8]
    condition = cs48["avg_basket_size"] > 67
    truth = condition.all()
    if truth:
        expl = f"All {len(cs48)} stores with satisfaction 4.8 exceed basket size 67."
    else:
        viol = cs48[~condition]
        expl = f"{len(viol)} store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All north stores have transactions above 2500."""
    north = df[df["region"] == "north"]
    condition = north["transactions"] > 2500
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have >2500 transactions."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate (transactions: {viol['transactions'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one store with staff count less than 12 and monthly sales above 80k."""
    cond = (df["staff_count"] < 12) & (df["monthly_sales_k"] > 80)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} store(s) meeting both criteria."
    else:
        expl = "No store satisfies both staff <12 and sales >80k."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is in the east region, then its average basket size is at least 66."""
    east = df[df["region"] == "east"]
    condition = east["avg_basket_size"] >= 66
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have basket size ≥66."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a store has transactions over 2500, then its customer satisfaction is at least 4.3."""
    high_trans = df[df["transactions"] > 2500]
    condition = high_trans["customer_satisfaction"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_trans)} high‑transaction stores meet satisfaction ≥4.3."
    else:
        viol = high_trans[~condition]
        expl = f"{len(viol)} store(s) violate (transactions: {viol['transactions'].tolist()}, satisfaction: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No store has an average basket size exceeding 68 while its monthly sales are below 140k."""
    viol = (df["avg_basket_size"] > 68) & (df["monthly_sales_k"] < 140)
    truth = not viol.any()
    if truth:
        expl = "No store violates the combined condition."
    else:
        count = viol.sum()
        expl = f"{count} store(s) violate (basket size >68 and sales <140k)."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All stores with staff count of 22 or more have monthly sales of at least 114k."""
    staff22 = df[df["staff_count"] >= 22]
    condition = staff22["monthly_sales_k"] >= 114
    truth = condition.all()
    if truth:
        expl = f"All {len(staff22)} stores with ≥22 staff meet sales ≥114k."
    else:
        viol = staff22[~condition]
        expl = f"{len(viol)} store(s) violate (staff: {viol['staff_count'].tolist()}, sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one store with exactly 12 staff members and customer satisfaction of 4.8."""
    cond = (df["staff_count"] == 12) & (df["customer_satisfaction"] == 4.8)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} store(s) with 12 staff and satisfaction 4.8."
    else:
        expl = "No store matches both criteria."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most stores have monthly sales exceeding 100k."""
    condition = df["monthly_sales_k"] > 100
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of stores exceed 100k (needs >50%)."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a store's customer satisfaction is 4.5, then its transactions are at least 1500."""
    cs45 = df[df["customer_satisfaction"] == 4.5]
    condition = cs45["transactions"] >= 1500
    truth = condition.all()
    if truth:
        expl = f"All {len(cs45)} stores with satisfaction 4.5 have ≥1500 transactions."
    else:
        viol = cs45[~condition]
        expl = f"{len(viol)} store(s) violate (transactions: {viol['transactions'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a store is in the south region, then its average basket size is below 68."""
    south = df[df["region"] == "south"]
    condition = south["avg_basket_size"] < 68
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have basket size <68."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one store with monthly sales below 80k and customer satisfaction of 4.5."""
    cond = (df["monthly_sales_k"] < 80) & (df["customer_satisfaction"] == 4.5)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} store(s) meeting both criteria."
    else:
        expl = "No store satisfies both low sales and satisfaction 4.5."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with customer satisfaction of 4.7 have monthly sales above 130k."""
    cs47 = df[df["customer_satisfaction"] == 4.7]
    condition = cs47["monthly_sales_k"] > 130
    truth = condition.all()
    if truth:
        expl = f"All {len(cs47)} stores with satisfaction 4.7 exceed 130k sales."
    else:
        viol = cs47[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_22.csv")
    # Convert numeric columns safely
    for col in ["monthly_sales_k", "transactions", "avg_basket_size", "staff_count", "customer_satisfaction"]:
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
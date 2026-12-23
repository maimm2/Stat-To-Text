import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All west region stores have monthly sales above 100k."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have monthly sales > 100k."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All east region stores have avg basket size between 54 and 56."""
    east = df[df["region"] == "east"]
    condition = east["avg_basket_size"].between(54, 56, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have avg basket size between 54 and 56."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate the rule (basket sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores have staff count greater than 10."""
    condition = df["staff_count"] > 10
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} out of {len(df)} stores have staff count > 10."
    else:
        expl = f"Only {count} out of {len(df)} stores have staff count > 10."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No store has customer satisfaction below 3.5."""
    condition = df["customer_satisfaction"] >= 3.5
    truth = condition.all()
    if truth:
        expl = "All stores have customer satisfaction >= 3.5."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have customer satisfaction below 3.5 (values: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a store is in the north region, then its monthly sales are at least 110k."""
    north = df[df["region"] == "north"]
    condition = north["monthly_sales_k"] >= 110
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have monthly sales >= 110k."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store has staff count greater than 20, then its customer satisfaction is at most 4.6."""
    high_staff = df[df["staff_count"] > 20]
    condition = high_staff["customer_satisfaction"] <= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_staff)} stores with staff > 20 have customer satisfaction <= 4.6."
    else:
        viol = high_staff[~condition]
        expl = f"{len(viol)} store(s) with staff > 20 violate the rule (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All stores with customer satisfaction 4.6 have staff count of at least 12."""
    cs_46 = df[df["customer_satisfaction"] == 4.6]
    condition = cs_46["staff_count"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(cs_46)} stores with satisfaction 4.6 have staff count >= 12."
    else:
        viol = cs_46[~condition]
        expl = f"{len(viol)} store(s) with satisfaction 4.6 violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No store has transactions less than 1490."""
    condition = df["transactions"] >= 1490
    truth = condition.all()
    if truth:
        expl = "All stores have transactions >= 1490."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have transactions < 1490 (values: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores with avg basket size above 60 have customer satisfaction above 4.4."""
    high_basket = df[df["avg_basket_size"] > 60]
    condition = high_basket["customer_satisfaction"] > 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(high_basket)} stores with basket size > 60 have satisfaction > 4.4."
    else:
        viol = high_basket[~condition]
        expl = f"{len(viol)} store(s) with basket size > 60 violate the rule (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most stores have avg basket size between 49 and 63."""
    condition = df["avg_basket_size"].between(49, 63, inclusive="both")
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} out of {len(df)} stores have avg basket size between 49 and 63."
    else:
        expl = f"Only {count} out of {len(df)} stores have avg basket size between 49 and 63."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No store has staff count less than 10."""
    condition = df["staff_count"] >= 10
    truth = condition.all()
    if truth:
        expl = "All stores have staff count >= 10."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have staff count < 10 (values: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a store is in the west region, then its staff count is at most 25."""
    west = df[df["region"] == "west"]
    condition = west["staff_count"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have staff count <= 25."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a store has monthly sales above 150k, then its transactions are above 2500."""
    high_sales = df[df["monthly_sales_k"] > 150]
    condition = high_sales["transactions"] > 2500
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with sales > 150k have transactions > 2500."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} store(s) with sales > 150k violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a store has avg basket size below 50, then its monthly sales are below 140k."""
    low_basket = df[df["avg_basket_size"] < 50]
    condition = low_basket["monthly_sales_k"] < 140
    truth = condition.all()
    if truth:
        expl = f"All {len(low_basket)} stores with basket size < 50 have sales < 140k."
    else:
        viol = low_basket[~condition]
        expl = f"{len(viol)} store(s) with basket size < 50 violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with customer satisfaction 4.2 have monthly sales below 140k."""
    cs_42 = df[df["customer_satisfaction"] == 4.2]
    condition = cs_42["monthly_sales_k"] < 140
    truth = condition.all()
    if truth:
        expl = f"All {len(cs_42)} stores with satisfaction 4.2 have sales < 140k."
    else:
        viol = cs_42[~condition]
        expl = f"{len(viol)} store(s) with satisfaction 4.2 violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No store has customer satisfaction above 4.6."""
    condition = df["customer_satisfaction"] <= 4.6
    truth = condition.all()
    if truth:
        expl = "All stores have customer satisfaction <= 4.6."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have satisfaction > 4.6 (values: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores with region south have avg basket size at least 59."""
    south = df[df["region"] == "south"]
    condition = south["avg_basket_size"] >= 59
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have avg basket size >= 59."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) violate the rule (basket sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All stores with staff count 26 have monthly sales of 150.1 or 138.9."""
    staff26 = df[df["staff_count"] == 26]
    condition = staff26["monthly_sales_k"].isin([150.1, 138.9])
    truth = condition.all()
    if truth:
        expl = f"All {len(staff26)} stores with staff count 26 have monthly sales 150.1 or 138.9."
    else:
        viol = staff26[~condition]
        expl = f"{len(viol)} store(s) with staff count 26 violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All stores with region east have monthly sales between 90 and 121k."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"].between(90, 121, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have monthly sales between 90k and 121k."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with staff count 11 have avg basket size 56.2 or 58.8."""
    staff11 = df[df["staff_count"] == 11]
    condition = staff11["avg_basket_size"].isin([56.2, 58.8])
    truth = condition.all()
    if truth:
        expl = f"All {len(staff11)} stores with staff count 11 have avg basket size 56.2 or 58.8."
    else:
        viol = staff11[~condition]
        expl = f"{len(viol)} store(s) with staff count 11 violate the rule (basket sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_72.csv")

    # Convert likely numeric columns safely.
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
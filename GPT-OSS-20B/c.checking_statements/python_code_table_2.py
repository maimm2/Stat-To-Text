import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales greater than 80k."""
    west = df[df["region"] == "west"]
    if west.empty:
        return True, "No west stores to evaluate; vacuously true."
    condition = west["monthly_sales_k"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have sales >80k."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All stores in the north region have average basket size at least 49.0."""
    north = df[df["region"] == "north"]
    if north.empty:
        return True, "No north stores to evaluate; vacuously true."
    condition = north["avg_basket_size"] >= 49.0
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have avg basket size ≥49.0."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate the rule (avg basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one store with customer satisfaction of 4.7."""
    exists = df["customer_satisfaction"] == 4.7
    truth = exists.any()
    if truth:
        count = exists.sum()
        expl = f"{count} store(s) have customer satisfaction 4.7."
    else:
        expl = "No store has customer satisfaction 4.7."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores have staff count greater than 12."""
    total = len(df)
    if total == 0:
        return True, "No stores to evaluate; vacuously true."
    count_gt12 = (df["staff_count"] > 12).sum()
    proportion = count_gt12 / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count_gt12} of {total}) of stores have staff count >12."
    else:
        expl = f"Only {proportion*100:.1f}% ({count_gt12} of {total}) of stores have staff count >12."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store has monthly sales less than 70k."""
    condition = df["monthly_sales_k"] >= 70
    truth = condition.all()
    if truth:
        expl = "All stores have monthly sales ≥70k."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store is in the east region, then its staff count is at least 16."""
    east = df[df["region"] == "east"]
    if east.empty:
        return True, "No east stores to evaluate; vacuously true."
    condition = east["staff_count"] >= 16
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have staff count ≥16."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store has customer satisfaction of 4.7, then its region is either north or south."""
    cs_4_7 = df[df["customer_satisfaction"] == 4.7]
    if cs_4_7.empty:
        return True, "No store with customer satisfaction 4.7; vacuously true."
    condition = cs_4_7["region"].isin(["north", "south"])
    truth = condition.all()
    if truth:
        expl = f"All {len(cs_4_7)} stores with CS 4.7 are in north or south."
    else:
        viol = cs_4_7[~condition]
        expl = f"{len(viol)} store(s) with CS 4.7 are in region(s): {', '.join(viol['region'].unique())}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores with average basket size above 60 have staff count less than 20."""
    high_basket = df[df["avg_basket_size"] > 60]
    if high_basket.empty:
        return True, "No stores with avg basket size >60; vacuously true."
    condition = high_basket["staff_count"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(high_basket)} stores with avg basket size >60 have staff count <20."
    else:
        viol = high_basket[~condition]
        expl = f"{len(viol)} store(s) violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores with monthly sales above 150k have staff count at least 16."""
    high_sales = df[df["monthly_sales_k"] > 150]
    if high_sales.empty:
        return True, "No stores with monthly sales >150k; vacuously true."
    condition = high_sales["staff_count"] >= 16
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} stores with sales >150k have staff count ≥16."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} store(s) violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one store with average basket size below 50."""
    exists = df["avg_basket_size"] < 50
    truth = exists.any()
    if truth:
        count = exists.sum()
        expl = f"{count} store(s) have avg basket size <50."
    else:
        expl = "No store has avg basket size <50."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No store has average basket size below 48."""
    condition = df["avg_basket_size"] >= 48
    truth = condition.all()
    if truth:
        expl = "All stores have avg basket size ≥48."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) violate the rule (avg basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a store has staff count above 20, then its monthly sales are above 90k."""
    high_staff = df[df["staff_count"] > 20]
    if high_staff.empty:
        return True, "No stores with staff count >20; vacuously true."
    condition = high_staff["monthly_sales_k"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(high_staff)} stores with staff count >20 have sales >90k."
    else:
        viol = high_staff[~condition]
        expl = f"{len(viol)} store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All stores with customer satisfaction of 3.7 have staff count less than 20."""
    cs_3_7 = df[df["customer_satisfaction"] == 3.7]
    if cs_3_7.empty:
        return True, "No stores with customer satisfaction 3.7; vacuously true."
    condition = cs_3_7["staff_count"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(cs_3_7)} stores with CS 3.7 have staff count <20."
    else:
        viol = cs_3_7[~condition]
        expl = f"{len(viol)} store(s) violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store with transactions over 2500."""
    exists = df["transactions"] > 2500
    truth = exists.any()
    if truth:
        count = exists.sum()
        expl = f"{count} store(s) have transactions >2500."
    else:
        expl = "No store has transactions >2500."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No store has transactions less than 1500."""
    condition = df["transactions"] >= 1500
    truth = condition.all()
    if truth:
        expl = "All stores have transactions ≥1500."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most stores have monthly sales between 90k and 170k."""
    total = len(df)
    if total == 0:
        return True, "No stores to evaluate; vacuously true."
    between = df["monthly_sales_k"].between(90, 170, inclusive="both")
    count_between = between.sum()
    proportion = count_between / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count_between} of {total}) of stores have sales between 90k and 170k."
    else:
        expl = f"Only {proportion*100:.1f}% ({count_between} of {total}) of stores have sales between 90k and 170k."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores in the south region have staff count at least 12."""
    south = df[df["region"] == "south"]
    if south.empty:
        return True, "No south stores to evaluate; vacuously true."
    condition = south["staff_count"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have staff count ≥12."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All stores with staff count less than 15 have monthly sales less than 140k."""
    low_staff = df[df["staff_count"] < 15]
    if low_staff.empty:
        return True, "No stores with staff count <15; vacuously true."
    condition = low_staff["monthly_sales_k"] < 140
    truth = condition.all()
    if truth:
        expl = f"All {len(low_staff)} stores with staff count <15 have sales <140k."
    else:
        viol = low_staff[~condition]
        expl = f"{len(viol)} store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No store has customer satisfaction below 3.5."""
    condition = df["customer_satisfaction"] >= 3.5
    truth = condition.all()
    if truth:
        expl = "All stores have customer satisfaction ≥3.5."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) violate the rule (customer satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with staff count exactly 25 have monthly sales between 140k and 170k."""
    exact_25 = df[df["staff_count"] == 25]
    if exact_25.empty:
        return True, "No stores with staff count exactly 25; vacuously true."
    between = exact_25["monthly_sales_k"].between(140, 170, inclusive="both")
    truth = between.all()
    if truth:
        expl = f"All {len(exact_25)} stores with staff count 25 have sales between 140k and 170k."
    else:
        viol = exact_25[~between]
        expl = f"{len(viol)} store(s) violate the rule (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_2.csv")

    # Convert numeric columns safely
    numeric_cols = ["monthly_sales_k", "transactions", "avg_basket_size", "staff_count", "customer_satisfaction"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Normalize region strings
    df["region"] = df["region"].str.lower()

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
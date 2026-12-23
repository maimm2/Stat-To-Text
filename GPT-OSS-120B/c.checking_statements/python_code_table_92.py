import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All west region stores have a customer satisfaction rating of at least 3.6."""
    west = df[df["region"] == "west"]
    condition = west["customer_satisfaction"] >= 3.6
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores satisfy the rating ≥3.6."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No south region store has monthly sales exceeding 100 k."""
    south = df[df["region"] == "south"]
    condition = south["monthly_sales_k"] <= 100
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south store(s) have sales ≤100 k."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) exceed 100 k (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The east region store has the highest monthly sales (170.7 k) among all stores."""
    east = df[df["region"] == "east"]
    if east.empty:
        return False, "No east region store found."
    east_max = east["monthly_sales_k"].max()
    overall_max = df["monthly_sales_k"].max()
    truth = (east_max == 170.7) and (overall_max == 170.7)
    if truth:
        expl = "East store sales = 170.7 k and this is the overall maximum."
    else:
        expl = f"East max = {east_max}, overall max = {overall_max} (expected 170.7)."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Every north region store has an average basket size of at least 49.0."""
    north = df[df["region"] == "north"]
    condition = north["avg_basket_size"] >= 49.0
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores satisfy basket size ≥49.0."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate (sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There is at least one west store with an average basket size above 66.0."""
    west = df[df["region"] == "west"]
    condition = west["avg_basket_size"] > 66.0
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} west store(s) have basket size >66.0."
    else:
        expl = "No west store exceeds basket size 66.0."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most stores (10 out of 15) have a customer satisfaction rating of 4.0 or higher."""
    total = len(df)
    count = (df["customer_satisfaction"] >= 4.0).sum()
    truth = count >= 10
    expl = f"{count} out of {total} stores have rating ≥4.0 (required ≥10)."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store employs 25 or more staff members, its monthly sales are at least 140 k."""
    high_staff = df[df["staff_count"] >= 25]
    condition = high_staff["monthly_sales_k"] >= 140
    truth = condition.all()
    if truth:
        expl = f"All {len(high_staff)} stores with ≥25 staff have sales ≥140 k."
    else:
        viol = high_staff[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No store with an average basket size below 50 has a customer satisfaction rating above 4.5."""
    low_basket = df[df["avg_basket_size"] < 50]
    condition = low_basket["customer_satisfaction"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(low_basket)} low‑basket stores have rating ≤4.5."
    else:
        viol = low_basket[~condition]
        expl = f"{len(viol)} store(s) violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores with monthly sales above 150 k have at least 14 staff members."""
    high_sales = df[df["monthly_sales_k"] > 150]
    condition = high_sales["staff_count"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} high‑sales stores have staff ≥14."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} store(s) violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The lowest customer satisfaction rating (3.6) occurs in both a north store and a west store."""
    min_rating = df["customer_satisfaction"].min()
    truth = min_rating == 3.6
    if not truth:
        expl = f"Lowest rating is {min_rating}, not 3.6."
        return False, expl
    north_has = not df[(df["region"] == "north") & (df["customer_satisfaction"] == 3.6)].empty
    west_has = not df[(df["region"] == "west") & (df["customer_satisfaction"] == 3.6)].empty
    truth = north_has and west_has
    if truth:
        expl = "Both north and west regions contain a store with rating 3.6."
    else:
        missing = []
        if not north_has:
            missing.append("north")
        if not west_has:
            missing.append("west")
        expl = f"Rating 3.6 missing in: {', '.join(missing)}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There is at least one north store whose monthly sales are below 100 k."""
    north = df[df["region"] == "north"]
    truth = (north["monthly_sales_k"] < 100).any()
    if truth:
        expl = f"{(north['monthly_sales_k'] < 100).sum()} north store(s) have sales <100 k."
    else:
        expl = "No north store has sales below 100 k."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most west stores (5 out of 7) have an average basket size greater than 50."""
    west = df[df["region"] == "west"]
    count_gt = (west["avg_basket_size"] > 50).sum()
    truth = count_gt >= 5
    expl = f"{count_gt} out of {len(west)} west stores have basket size >50 (required ≥5)."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Any store with a customer satisfaction rating of 4.8 is located in the west region."""
    rating_48 = df[df["customer_satisfaction"] == 4.8]
    if rating_48.empty:
        return True, "No store has rating 4.8, condition vacuously true."
    condition = rating_48["region"] == "west"
    truth = condition.all()
    if truth:
        expl = f"All {len(rating_48)} stores with rating 4.8 are in west."
    else:
        viol = rating_48[~condition]
        expl = f"{len(viol)} store(s) with rating 4.8 are not west (regions: {', '.join(viol['region'].tolist())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No east region store has fewer than 15 staff members."""
    east = df[df["region"] == "east"]
    condition = east["staff_count"] >= 15
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have staff ≥15."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) have staff <15 (counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with more than 2,500 transactions have an average basket size below 55."""
    high_tx = df[df["transactions"] > 2500]
    condition = high_tx["avg_basket_size"] < 55
    truth = condition.all()
    if truth:
        expl = f"All {len(high_tx)} high‑transaction stores have basket size <55."
    else:
        viol = high_tx[~condition]
        expl = f"{len(viol)} store(s) violate (basket sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The store with the highest staff count (26) also has a customer satisfaction rating of 4.6."""
    max_staff = df["staff_count"].max()
    if max_staff != 26:
        return False, f"Maximum staff count is {max_staff}, not 26."
    top = df[df["staff_count"] == max_staff]
    condition = top["customer_satisfaction"] == 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(top)} store(s) with 26 staff have rating 4.6."
    else:
        viol = top[~condition]
        expl = f"{len(viol)} store(s) with 26 staff have different rating (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There is at least one west store that employs exactly 20 staff members."""
    west = df[df["region"] == "west"]
    truth = (west["staff_count"] == 20).any()
    if truth:
        expl = f"{(west['staff_count'] == 20).sum()} west store(s) have exactly 20 staff."
    else:
        expl = "No west store employs exactly 20 staff."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Every north region store’s monthly sales fall between 86 k and 170 k."""
    north = df[df["region"] == "north"]
    condition = north["monthly_sales_k"].between(86, 170, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have sales within 86‑170 k."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No store with an average basket size above 68 has a customer satisfaction rating below 4.5."""
    high_basket = df[df["avg_basket_size"] > 68]
    condition = high_basket["customer_satisfaction"] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(high_basket)} high‑basket stores have rating ≥4.5."
    else:
        viol = high_basket[~condition]
        expl = f"{len(viol)} store(s) violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The sole south region store has an average basket size of 64.2."""
    south = df[df["region"] == "south"]
    if len(south) != 1:
        return False, f"South region store count is {len(south)}, expected exactly 1."
    truth = south.iloc[0]["avg_basket_size"] == 64.2
    if truth:
        expl = "The single south store has basket size 64.2."
    else:
        expl = f"South store basket size is {south.iloc[0]['avg_basket_size']}, not 64.2."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_92.csv")
    # Convert columns to numeric where possible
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
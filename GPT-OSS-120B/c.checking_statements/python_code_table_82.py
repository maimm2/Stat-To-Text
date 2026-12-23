import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales of at least 102.9 k."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] >= 102.9
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores meet the threshold."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) below 102.9 k (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No store in the east region has a customer satisfaction rating below 4.0."""
    east = df[df["region"] == "east"]
    condition = east["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have satisfaction ≥4.0."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) below 4.0 (ratings: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The highest customer satisfaction rating (4.8) belongs to a store in the west region."""
    max_sat = df["customer_satisfaction"].max()
    truth = max_sat == 4.8 and any(df[(df["customer_satisfaction"] == max_sat) & (df["region"] == "west")].index)
    if truth:
        expl = f"Maximum rating is 4.8 and at least one such store is in the west."
    else:
        expl = f"Maximum rating is {max_sat}, or no 4.8 store is in the west."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one store with an average basket size above 67.0."""
    condition = df["avg_basket_size"] > 67.0
    truth = condition.any()
    if truth:
        store = df[condition].iloc[0]
        expl = f"Store {store['store_id']} has avg basket size {store['avg_basket_size']}."
    else:
        expl = "No store exceeds 67.0."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All stores with a staff count of 24 or more have monthly sales above 150 k."""
    subset = df[df["staff_count"] >= 24]
    condition = subset["monthly_sales_k"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying stores meet the sales threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) with staff ≥24 have sales ≤150 k (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most stores (11 out of 15) have a customer satisfaction rating of 4.0 or higher."""
    total = len(df)
    count = (df["customer_satisfaction"] >= 4.0).sum()
    truth = count >= 11
    expl = f"{count} out of {total} stores have rating ≥4.0."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store is in the north region, its average basket size is at least 50.9."""
    north = df[df["region"] == "north"]
    condition = north["avg_basket_size"] >= 50.9
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores meet the basket size threshold."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) below 50.9 (sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No store with monthly sales below 100 k has a customer satisfaction rating above 4.5."""
    subset = df[df["monthly_sales_k"] < 100]
    condition = subset["customer_satisfaction"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑sales stores have satisfaction ≤4.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()}, rating: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The store with the highest number of transactions (2,721) also has the lowest customer satisfaction (3.6)."""
    max_tx = df["transactions"].max()
    min_sat = df["customer_satisfaction"].min()
    truth = (max_tx == 2721) and (min_sat == 3.6) and \
            all(df[df["transactions"] == max_tx]["customer_satisfaction"] == 3.6)
    if truth:
        expl = f"Max transactions = 2721 and that store's satisfaction = 3.6, which is the minimum."
    else:
        expl = f"Max transactions = {max_tx} (expected 2721) or min satisfaction = {min_sat} (expected 3.6) or mismatch."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a store has a customer satisfaction rating of 4.8, then its average basket size exceeds 64."""
    subset = df[df["customer_satisfaction"] == 4.8]
    condition = subset["avg_basket_size"] > 64
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with rating 4.8 exceed basket size 64."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) with rating 4.8 do not exceed 64 (sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Exactly five stores are located in the west region."""
    count = (df["region"] == "west").sum()
    truth = count == 5
    expl = f"{count} stores found in west region."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The average monthly sales of stores in the east region is greater than 130 k."""
    east = df[df["region"] == "east"]
    avg_sales = east["monthly_sales_k"].mean()
    truth = avg_sales > 130
    expl = f"East average sales = {avg_sales:.2f} k."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All north‑region stores have a staff count of 18 or fewer."""
    north = df[df["region"] == "north"]
    condition = north["staff_count"] <= 18
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have staff ≤18."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) exceed 18 staff (counts: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The store with the lowest average basket size (49.2) is in the west region."""
    min_basket = df["avg_basket_size"].min()
    truth = (min_basket == 49.2) and any(df[(df["avg_basket_size"] == min_basket) & (df["region"] == "west")].index)
    if truth:
        expl = f"Minimum basket size is 49.2 and at least one such store is in west."
    else:
        expl = f"Minimum basket size is {min_basket}, or no 49.2 store is in west."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. At least one store in the west region has monthly sales exceeding 180 k."""
    condition = (df["region"] == "west") & (df["monthly_sales_k"] > 180)
    truth = condition.any()
    if truth:
        store = df[condition].iloc[0]
        expl = f"Store {store['store_id']} has sales {store['monthly_sales_k']} k."
    else:
        expl = "No west store exceeds 180 k sales."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. At least eight stores have staff counts of 15 or more."""
    count = (df["staff_count"] >= 15).sum()
    truth = count >= 8
    expl = f"{count} stores have staff ≥15."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a store’s monthly sales are above 170 k, its staff count is at least 13."""
    subset = df[df["monthly_sales_k"] > 170]
    condition = subset["staff_count"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑sales stores meet staff ≥13."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()}, staff: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The median customer satisfaction rating across all stores is 4.3."""
    median = df["customer_satisfaction"].median()
    truth = median == 4.3
    expl = f"Median satisfaction = {median}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The total number of transactions across all stores exceeds 30 000."""
    total_tx = df["transactions"].sum()
    truth = total_tx > 30000
    expl = f"Total transactions = {total_tx}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The store with the smallest staff count (10) has a customer satisfaction rating of 3.9."""
    min_staff = df["staff_count"].min()
    truth = (min_staff == 10) and all(df[df["staff_count"] == min_staff]["customer_satisfaction"] == 3.9)
    if truth:
        expl = f"Minimum staff count is 10 and those store(s) have satisfaction 3.9."
    else:
        expl = f"Minimum staff count is {min_staff} (expected 10) or satisfaction mismatch."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_82.csv")
    # Convert numeric columns safely
    for col in ["monthly_sales_k", "transactions", "avg_basket_size", "staff_count", "customer_satisfaction"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
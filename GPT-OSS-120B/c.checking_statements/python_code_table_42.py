import pandas as pd
import numpy as np

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores with a customer satisfaction rating of 4.8 have monthly sales above 108 k."""
    subset = df[df["customer_satisfaction"] == 4.8]
    condition = subset["monthly_sales_k"] > 108
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with rating 4.8 have sales >108k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. The store with the highest monthly sales (159.7 k) also has a customer satisfaction rating of 4.8."""
    max_sales = df["monthly_sales_k"].max()
    top_store = df[df["monthly_sales_k"] == max_sales]
    truth = np.isclose(max_sales, 159.7, atol=0.01) and (top_store["customer_satisfaction"] == 4.8).all()
    if truth:
        expl = f"Highest sales = {max_sales}k and rating = 4.8."
    else:
        expl = f"Highest sales = {max_sales}k (expected 159.7k) or rating not 4.8 (found {top_store['customer_satisfaction'].unique()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The store with the lowest monthly sales (82.4 k) still has an average basket size (65.7) above the overall average of approximately 59.8."""
    min_sales = df["monthly_sales_k"].min()
    low_store = df[df["monthly_sales_k"] == min_sales]
    overall_avg = df["avg_basket_size"].mean()
    condition = low_store["avg_basket_size"].iloc[0] > overall_avg
    truth = np.isclose(min_sales, 82.4, atol=0.01) and condition
    if truth:
        expl = f"Lowest sales = {min_sales}k; basket size {low_store['avg_basket_size'].iloc[0]} > overall avg {overall_avg:.2f}."
    else:
        expl = f"Lowest sales = {min_sales}k (expected 82.4k) or basket size not above overall avg (basket {low_store['avg_basket_size'].iloc[0]}, overall {overall_avg:.2f})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The store with the largest staff count (26) has a customer satisfaction rating below 4.0."""
    max_staff = df["staff_count"].max()
    store = df[df["staff_count"] == max_staff]
    truth = np.isclose(max_staff, 26, atol=0.01) and (store["customer_satisfaction"] < 4.0).all()
    if truth:
        expl = f"Largest staff = {max_staff}; rating = {store['customer_satisfaction'].iloc[0]:.2f} (<4.0)."
    else:
        expl = f"Largest staff = {max_staff} (expected 26) or rating not <4.0 (found {store['customer_satisfaction'].unique()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The store with the fewest staff members (10) has a customer satisfaction rating below 4.0."""
    min_staff = df["staff_count"].min()
    store = df[df["staff_count"] == min_staff]
    truth = np.isclose(min_staff, 10, atol=0.01) and (store["customer_satisfaction"] < 4.0).all()
    if truth:
        expl = f"Fewest staff = {min_staff}; rating = {store['customer_satisfaction'].iloc[0]:.2f} (<4.0)."
    else:
        expl = f"Fewest staff = {min_staff} (expected 10) or rating not <4.0 (found {store['customer_satisfaction'].unique()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. East region stores have a slightly higher average monthly sales (≈116.9 k) than west region stores (≈114.3 k)."""
    east_avg = df.loc[df["region"] == "East", "monthly_sales_k"].mean()
    west_avg = df.loc[df["region"] == "West", "monthly_sales_k"].mean()
    truth = east_avg > west_avg
    expl = f"East avg = {east_avg:.2f}k, West avg = {west_avg:.2f}k."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. South region stores have the highest average customer satisfaction (≈4.77) among all regions."""
    region_means = df.groupby("region")["customer_satisfaction"].mean()
    top_region = region_means.idxmax()
    truth = top_region == "South"
    expl = f"Region means: {region_means.to_dict()}; highest = {top_region}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one store in the south region with a customer satisfaction rating of 4.8."""
    subset = df[(df["region"] == "South") & (df["customer_satisfaction"] == 4.8)]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching store(s)." if truth else "No matching store found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All but one store have more than 10 staff members."""
    count_gt10 = (df["staff_count"] > 10).sum()
    truth = count_gt10 == len(df) - 1
    expl = f"{count_gt10} stores >10 staff; total stores = {len(df)}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The minimum average basket size observed is 48.8."""
    min_basket = df["avg_basket_size"].min()
    truth = np.isclose(min_basket, 48.8, atol=0.01)
    expl = f"Minimum basket size = {min_basket} (expected 48.8)."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a store is in the west region, then its customer satisfaction is at most 4.3."""
    west = df[df["region"] == "West"]
    condition = west["customer_satisfaction"] <= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} West stores satisfy ≤4.3."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} West store(s) exceed 4.3 (values: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a store has a staff count of 20 or more, then its monthly sales are at least 82.4 k."""
    subset = df[df["staff_count"] >= 20]
    condition = subset["monthly_sales_k"] >= 82.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with staff≥20 have sales ≥82.4k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists an east‑region store (B042008) with transactions above 2,600 and a customer satisfaction of 4.5."""
    store = df[df["store_id"] == "B042008"]
    condition = not store.empty and (store["region"].iloc[0] == "East") and (store["transactions"].iloc[0] > 2600) and np.isclose(store["customer_satisfaction"].iloc[0], 4.5, atol=0.01)
    truth = condition
    if truth:
        expl = "Store B042008 meets all criteria."
    else:
        expl = f"Store B042008 details: {store.iloc[0].to_dict() if not store.empty else 'not found'}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. More than half of the stores have monthly sales above 100 k."""
    count = (df["monthly_sales_k"] > 100).sum()
    truth = count > len(df) / 2
    expl = f"{count}/{len(df)} stores >100k."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with a customer satisfaction of 4.8 have staff counts of at least 11."""
    subset = df[df["customer_satisfaction"] == 4.8]
    condition = subset["staff_count"] >= 11
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with rating 4.8 have staff ≥11."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (staff counts: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No store in the north region has a customer satisfaction below 4.0."""
    north = df[df["region"] == "North"]
    condition = north["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} North stores have satisfaction ≥4.0."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} North store(s) below 4.0 (values: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a store’s transactions exceed 2,500, then its average basket size is at least 58."""
    subset = df[df["transactions"] > 2500]
    condition = subset["avg_basket_size"] >= 58
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with >2500 transactions have basket ≥58."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists a store with exactly 21 staff members (B042003)."""
    store = df[(df["store_id"] == "B042003") & (df["staff_count"] == 21)]
    truth = not store.empty
    expl = "Store B042003 found with 21 staff." if truth else "No matching store found."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. At least two‑thirds of the stores have a customer satisfaction rating of 4.0 or higher."""
    count = (df["customer_satisfaction"] >= 4.0).sum()
    truth = count >= (2/3) * len(df)
    expl = f"{count}/{len(df)} stores have satisfaction ≥4.0."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. West region stores never have a customer satisfaction rating above 4.3."""
    west = df[df["region"] == "West"]
    condition = west["customer_satisfaction"] <= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} West stores have satisfaction ≤4.3."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} West store(s) exceed 4.3 (values: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_42.csv")
    # Convert columns that should be numeric
    numeric_cols = ["monthly_sales_k", "transactions", "avg_basket_size", "staff_count", "customer_satisfaction"]
    for col in numeric_cols:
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
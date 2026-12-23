import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All north region stores have a customer satisfaction rating of at least 4.1."""
    north = df[df["region"] == "north"]
    condition = north["customer_satisfaction"] >= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores satisfy the rating ≥4.1."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No south region store has more than 14 staff members."""
    south = df[df["region"] == "south"]
    condition = south["staff_count"] <= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have ≤14 staff."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south stores exceed 14 staff (counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores have an average basket size greater than 50."""
    condition = df["avg_basket_size"] > 50
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of stores have basket >50."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Every store with monthly sales exceeding 140k has an average basket size greater than 50."""
    high_sales = df[df["monthly_sales_k"] > 140]
    condition = high_sales["avg_basket_size"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sales)} high‑sales stores satisfy basket >50."
    else:
        viol = high_sales[~condition]
        expl = f"{len(viol)} high‑sales stores violate (basket sizes: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one west region store with a customer satisfaction rating below 4.0."""
    condition = (df["region"] == "west") & (df["customer_satisfaction"] < 4.0)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} west store(s) have rating <4.0."
    else:
        expl = "No west store has rating <4.0."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All east region stores have staff counts of either 24 or 25."""
    east = df[df["region"] == "east"]
    condition = east["staff_count"].isin([24, 25])
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have staff 24 or 25."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east stores violate (counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The store with the highest monthly sales (B012001) has a customer satisfaction rating of 4.5."""
    row = df[df["store_id"] == "B012001"]
    if row.empty:
        return False, "Store B012001 not found."
    rating = row.iloc[0]["customer_satisfaction"]
    truth = rating == 4.5
    expl = f"Rating is {rating}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The lowest customer satisfaction rating among all stores is 3.7, observed in both B012008 (west) and B012013 (east)."""
    min_rating = df["customer_satisfaction"].min()
    condition_min = df["customer_satisfaction"] == min_rating
    stores_min = df[condition_min]["store_id"].tolist()
    required = {"B012008", "B012013"}
    truth = (min_rating == 3.7) and required.issubset(set(stores_min))
    expl = f"Min rating = {min_rating}. Stores with min: {stores_min}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most stores have at least 13 staff members."""
    condition = df["staff_count"] >= 13
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of stores have staff ≥13."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The east region has the highest average number of transactions per store (approximately 2,134)."""
    avg_by_region = df.groupby("region")["transactions"].mean()
    max_region = avg_by_region.idxmax()
    truth = max_region == "east"
    expl = f"Avg transactions: {avg_by_region.to_dict()} (max region: {max_region})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The largest average basket size recorded is 67.8, observed at B012002 (north)."""
    max_basket = df["avg_basket_size"].max()
    row = df[df["store_id"] == "B012002"]
    condition = (max_basket == 67.8) and (not row.empty) and (row.iloc[0]["avg_basket_size"] == 67.8)
    truth = condition
    expl = f"Max basket = {max_basket}. B012002 basket = {row.iloc[0]['avg_basket_size'] if not row.empty else 'N/A'}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All stores with 21 staff members have customer satisfaction of at least 4.0."""
    subset = df[df["staff_count"] == 21]
    condition = subset["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 21 staff meet rating ≥4.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The average customer satisfaction across all stores is approximately 4.23."""
    mean_sat = df["customer_satisfaction"].mean()
    truth = abs(mean_sat - 4.23) <= 0.05
    expl = f"Mean satisfaction = {mean_sat:.3f}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The north region has the lowest average monthly sales per store (about 117k)."""
    avg_sales = df.groupby("region")["monthly_sales_k"].mean()
    min_region = avg_sales.idxmin()
    truth = min_region == "north"
    expl = f"Avg sales by region: {avg_sales.to_dict()} (lowest region: {min_region})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The highest transaction count is 2,673, recorded at B012010 (east)."""
    max_tx = df["transactions"].max()
    row = df[df["store_id"] == "B012010"]
    condition = (max_tx == 2673) and (not row.empty) and (row.iloc[0]["transactions"] == 2673)
    truth = condition
    expl = f"Max transactions = {max_tx}. B012010 transactions = {row.iloc[0]['transactions'] if not row.empty else 'N/A'}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All stores with a customer satisfaction rating of 3.7 have monthly sales above 140k."""
    subset = df[df["customer_satisfaction"] == 3.7]
    condition = subset["monthly_sales_k"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with rating 3.7 have sales >140k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There is at least one store with an average basket size above 65 and fewer than 12 staff members (B012006)."""
    condition = (df["avg_basket_size"] > 65) & (df["staff_count"] < 12)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} store(s) satisfy the criteria."
    else:
        expl = "No store satisfies both conditions."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most stores have a customer satisfaction rating of 4.0 or higher."""
    condition = df["customer_satisfaction"] >= 4.0
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of stores have rating ≥4.0."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No west region store has monthly sales below 80k."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have sales ≥80k."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with 24 staff members have customer satisfaction ratings of either 3.7 or 4.2."""
    subset = df[df["staff_count"] == 24]
    condition = subset["customer_satisfaction"].isin([3.7, 4.2])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 24 staff have rating 3.7 or 4.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (ratings: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_12.csv")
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
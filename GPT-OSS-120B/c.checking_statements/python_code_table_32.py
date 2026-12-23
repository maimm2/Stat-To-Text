import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All west stores have at least 15 staff members."""
    west = df[df["region"] == "west"]
    condition = west["staff_count"] >= 15
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have staff >= 15."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west stores violate (staff counts: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No south store has more than 13 staff members."""
    south = df[df["region"] == "south"]
    condition = south["staff_count"] <= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have staff <= 13."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south stores exceed 13 staff (counts: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All north stores have customer satisfaction of at least 4.6."""
    north = df[df["region"] == "north"]
    condition = north["customer_satisfaction"] >= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores satisfy cs >= 4.6."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate (cs: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The only east store (B032011) has the highest monthly sales (175.7k) among all stores."""
    east = df[df["region"] == "east"]
    if len(east) != 1:
        truth = False
        expl = f"Expected exactly 1 east store, found {len(east)}."
        return truth, expl
    store = east.iloc[0]
    max_sales = df["monthly_sales_k"].max()
    truth = (store["store_id"] == "B032011") and (store["monthly_sales_k"] == max_sales)
    if truth:
        expl = f"East store B032011 has sales {store['monthly_sales_k']}k which is the maximum."
    else:
        expl = f"East store details: id={store['store_id']}, sales={store['monthly_sales_k']}k, max={max_sales}k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The only east store also has the lowest average basket size (48.4) in the dataset."""
    east = df[df["region"] == "east"]
    if len(east) != 1:
        truth = False
        expl = f"Expected exactly 1 east store, found {len(east)}."
        return truth, expl
    store = east.iloc[0]
    min_basket = df["avg_basket_size"].min()
    truth = store["avg_basket_size"] == min_basket
    if truth:
        expl = f"East store basket size {store['avg_basket_size']} is the minimum."
    else:
        expl = f"East store basket size {store['avg_basket_size']} vs minimum {min_basket}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most west stores (9 out of 10) have monthly sales exceeding 100k."""
    west = df[df["region"] == "west"]
    total = len(west)
    high = (west["monthly_sales_k"] > 100).sum()
    truth = total >= 10 and high >= 9
    expl = f"{high} of {total} west stores have sales > 100k."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most stores (8 out of 15) have customer satisfaction of at least 4.0."""
    total = len(df)
    high = (df["customer_satisfaction"] >= 4.0).sum()
    truth = total >= 15 and high >= 8
    expl = f"{high} of {total} stores have cs >= 4.0."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores with average basket size above 60 have monthly sales above 150k."""
    subset = df[df["avg_basket_size"] > 60]
    condition = subset["monthly_sales_k"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores satisfy sales > 150k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The three stores with the highest average basket sizes (66.1, 63.0, 60.3) all have monthly sales above 160k."""
    top3 = df.nlargest(3, "avg_basket_size")
    expected = {66.1, 63.0, 60.3}
    actual = set(top3["avg_basket_size"].round(1))
    sales_ok = (top3["monthly_sales_k"] > 160).all()
    truth = expected.issubset(actual) and sales_ok
    if truth:
        expl = f"Top3 basket sizes match expected and all have sales > 160k."
    else:
        expl = f"Top3 basket sizes: {top3['avg_basket_size'].tolist()}, sales: {top3['monthly_sales_k'].tolist()}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No south store has monthly sales above 90k."""
    south = df[df["region"] == "south"]
    condition = south["monthly_sales_k"] <= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have sales <= 90k."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south stores exceed 90k (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All north stores have monthly sales above 96k."""
    north = df[df["region"] == "north"]
    condition = north["monthly_sales_k"] > 96
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have sales > 96k."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Stores with staff count of exactly 15 have monthly sales between 130k and 150k."""
    subset = df[df["staff_count"] == 15]
    condition = subset["monthly_sales_k"].between(130, 150, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 15 staff have sales in [130,150]k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The store with the highest staff count (22) has one of the lowest monthly sales (77.7k)."""
    max_staff = df["staff_count"].max()
    min_sales = df["monthly_sales_k"].min()
    high_staff = df[df["staff_count"] == max_staff]
    condition = high_staff["monthly_sales_k"].eq(min_sales).any()
    truth = (max_staff == 22) and condition
    if truth:
        expl = f"Store(s) with 22 staff have sales {min_sales}k, the minimum."
    else:
        expl = f"Max staff={max_staff}, min sales={min_sales}. Staff 22 rows sales: {high_staff['monthly_sales_k'].tolist()}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The two stores with transactions over 2600 each have monthly sales below 90k."""
    high_tx = df[df["transactions"] > 2600]
    truth = len(high_tx) == 2 and (high_tx["monthly_sales_k"] < 90).all()
    if truth:
        expl = f"Exactly 2 stores exceed 2600 tx and both have sales < 90k."
    else:
        expl = f"Found {len(high_tx)} stores >2600 tx; sales list: {high_tx['monthly_sales_k'].tolist()}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Every west store with customer satisfaction below 4.0 has an average basket size above 53."""
    subset = df[(df["region"] == "west") & (df["customer_satisfaction"] < 4.0)]
    condition = subset["avg_basket_size"] > 53
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying west stores have basket > 53."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All stores with staff count of 18 have customer satisfaction of either 3.9 or 4.6."""
    subset = df[df["staff_count"] == 18]
    condition = subset["customer_satisfaction"].isin([3.9, 4.6])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 18 staff have cs 3.9 or 4.6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (cs: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The store with the lowest monthly sales (77.7k) is also the west store with the highest staff count (22)."""
    min_sales = df["monthly_sales_k"].min()
    low_store = df[df["monthly_sales_k"] == min_sales].iloc[0]
    max_staff = df["staff_count"].max()
    truth = (low_store["region"] == "west") and (low_store["staff_count"] == max_staff) and (max_staff == 22)
    if truth:
        expl = f"Lowest-sales store is west with staff {low_store['staff_count']} (max)."
    else:
        expl = f"Lowest-sales store region={low_store['region']}, staff={low_store['staff_count']}, max staff={max_staff}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Among stores with average basket size between 55 and 60, monthly sales span from 77.7k to 149.2k."""
    subset = df[df["avg_basket_size"].between(55, 60, inclusive="both")]
    if subset.empty:
        truth = False
        expl = "No stores fall in the 55-60 basket size range."
        return truth, expl
    min_sales = subset["monthly_sales_k"].min()
    max_sales = subset["monthly_sales_k"].max()
    truth = (abs(min_sales - 77.7) < 1e-6) and (abs(max_sales - 149.2) < 1e-6)
    expl = f"Observed sales range: {min_sales}k to {max_sales}k."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Every store in the north region has a higher customer satisfaction rating than any store in the south region."""
    north_min = df[df["region"] == "north"]["customer_satisfaction"].min()
    south_max = df[df["region"] == "south"]["customer_satisfaction"].max()
    truth = north_min > south_max
    expl = f"North min cs={north_min}, South max cs={south_max}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store is in the west region, its average basket size is between 49.8 and 66.1."""
    west = df[df["region"] == "west"]
    condition = west["avg_basket_size"].between(49.8, 66.1, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have basket size within [49.8,66.1]."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west stores violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_32.csv")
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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All north region stores have at least 16 staff members."""
    north = df[df["region"] == "north"]
    condition = north["staff_count"] >= 16
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have staff >= 16."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate (staff counts: {', '.join(map(str, viol['staff_count']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No east region store has monthly sales below 77.5 thousand."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] >= 77.5
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have sales >= 77.5k."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east stores violate (sales: {', '.join(map(str, viol['monthly_sales_k']))}k)."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most stores have a customer satisfaction rating of at least 4.0."""
    condition = df["customer_satisfaction"] >= 4.0
    count = condition.sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} stores satisfy (>=4.0)."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The store B052001 has the highest monthly sales (171.8 k) among all stores."""
    max_sales = df["monthly_sales_k"].max()
    b052001_sales = df.loc[df["store_id"] == "B052001", "monthly_sales_k"]
    if b052001_sales.empty:
        truth = False
        expl = "Store B052001 not found."
    else:
        sales_val = b052001_sales.iloc[0]
        truth = (sales_val == max_sales) and (abs(sales_val - 171.8) < 1e-6)
        expl = f"B052001 sales = {sales_val}k; max sales = {max_sales}k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. For all stores with customer satisfaction of 4.6 or higher, monthly sales are at least 84.5 k."""
    subset = df[df["customer_satisfaction"] >= 4.6]
    condition = subset["monthly_sales_k"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying stores meet the sales threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {', '.join(map(str, viol['monthly_sales_k']))}k)."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one south region store with fewer than 15 staff members (e.g., B052008)."""
    south = df[df["region"] == "south"]
    condition = south["staff_count"] < 15
    truth = condition.any()
    if truth:
        viol = south[condition]
        expl = f"{len(viol)} south store(s) have staff <15 (e.g., {', '.join(viol['store_id'].tolist())})."
    else:
        expl = "No south store has staff <15."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All west region stores have an average basket size greater than 58."""
    west = df[df["region"] == "west"]
    condition = west["avg_basket_size"] > 58
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have basket size >58."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west stores violate (basket sizes: {', '.join(map(str, viol['avg_basket_size']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The average monthly sales across all 15 stores is approximately 135 k."""
    avg_sales = df["monthly_sales_k"].mean()
    truth = abs(avg_sales - 135) <= 1.0  # tolerance of 1k
    expl = f"Average sales = {avg_sales:.2f}k."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The store B052007 has the lowest customer satisfaction rating (3.6) in the dataset."""
    min_cs = df["customer_satisfaction"].min()
    b052007_cs = df.loc[df["store_id"] == "B052007", "customer_satisfaction"]
    if b052007_cs.empty:
        truth = False
        expl = "Store B052007 not found."
    else:
        cs_val = b052007_cs.iloc[0]
        truth = (cs_val == min_cs) and (abs(cs_val - 3.6) < 1e-6)
        expl = f"B052007 rating = {cs_val}; min rating = {min_cs}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The north region has the lowest average customer satisfaction among the four regions."""
    region_means = df.groupby("region")["customer_satisfaction"].mean()
    min_region = region_means.idxmin()
    truth = min_region == "north"
    expl = f"Region averages: {region_means.to_dict()}; lowest = {min_region}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There are more stores in the south region (5) than in any other region."""
    counts = df["region"].value_counts()
    south_count = counts.get("south", 0)
    max_other = counts.drop("south", errors="ignore").max() if len(counts) > 1 else 0
    truth = south_count > max_other
    expl = f"South count = {south_count}; other max = {max_other}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All stores with a staff count of 26 have monthly sales above 136 k."""
    subset = df[df["staff_count"] == 26]
    condition = subset["monthly_sales_k"] > 136
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 26 staff have sales >136k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {', '.join(map(str, viol['monthly_sales_k']))}k)."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All stores with monthly sales above 160 k have an average basket size of at least 60."""
    subset = df[df["monthly_sales_k"] > 160]
    condition = subset["avg_basket_size"] >= 60
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑sales stores meet basket size >=60."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (basket sizes: {', '.join(map(str, viol['avg_basket_size']))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The maximum staff count observed is 26, found in stores B052006 and B052010."""
    max_staff = df["staff_count"].max()
    stores_max = set(df.loc[df["staff_count"] == max_staff, "store_id"])
    expected = {"B052006", "B052010"}
    truth = (max_staff == 26) and (stores_max == expected)
    expl = f"Max staff = {max_staff}; stores with max = {stores_max}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most stores have an average basket size greater than 60."""
    condition = df["avg_basket_size"] > 60
    count = condition.sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} stores satisfy (>60)."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All east region stores have a customer satisfaction rating of at least 3.6."""
    east = df[df["region"] == "east"]
    condition = east["customer_satisfaction"] >= 3.6
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have rating >=3.6."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east stores violate (ratings: {', '.join(map(str, viol['customer_satisfaction']))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No north region store has an average basket size below 60."""
    north = df[df["region"] == "north"]
    condition = north["avg_basket_size"] >= 60
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have basket size >=60."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north stores violate (basket sizes: {', '.join(map(str, viol['avg_basket_size']))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The total number of transactions across all stores exceeds 30 000."""
    total_tx = df["transactions"].sum()
    truth = total_tx > 30000
    expl = f"Total transactions = {total_tx}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The store B052011 has the lowest average basket size (51.9) among all stores."""
    min_basket = df["avg_basket_size"].min()
    b052011_basket = df.loc[df["store_id"] == "B052011", "avg_basket_size"]
    if b052011_basket.empty:
        truth = False
        expl = "Store B052011 not found."
    else:
        val = b052011_basket.iloc[0]
        truth = (val == min_basket) and (abs(val - 51.9) < 1e-6)
        expl = f"B052011 basket = {val}; min basket = {min_basket}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. West region stores have an average staff count of about 20.7."""
    west_staff_mean = df.loc[df["region"] == "west", "staff_count"].mean()
    truth = abs(west_staff_mean - 20.7) <= 0.5  # tolerance ±0.5
    expl = f"West average staff = {west_staff_mean:.2f}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_52.csv")
    # Convert numeric columns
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
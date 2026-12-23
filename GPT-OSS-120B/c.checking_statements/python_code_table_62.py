import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales between 98.9k and 125.6k."""
    subset = df[df["region"] == "west"]
    condition = subset["monthly_sales_k"].between(98.9, 125.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} west stores satisfy the range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} west stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one store in the east region with monthly sales above 150k."""
    subset = df[(df["region"] == "east") & (df["monthly_sales_k"] > 150)]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching store(s)." if truth else "No east store exceeds 150k."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one store with average basket size above 65."""
    subset = df[df["avg_basket_size"] > 65]
    truth = not subset.empty
    expl = f"Found {len(subset)} store(s) with basket size >65." if truth else "No store exceeds 65."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores have customer satisfaction of at least 4.0."""
    condition = df["customer_satisfaction"] >= 4.0
    count = condition.sum()
    total = len(df)
    truth = count > total / 2
    expl = f"{count}/{total} stores meet the threshold."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a store is in the north region, then its monthly sales are at least 74.7k."""
    subset = df[df["region"] == "north"]
    condition = subset["monthly_sales_k"] >= 74.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} north stores have sales >=74.7k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} north store(s) violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store has staff count greater than 20, then its customer satisfaction is at most 4.4."""
    subset = df[df["staff_count"] > 20]
    condition = subset["customer_satisfaction"] <= 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with >20 staff satisfy satisfaction <=4.4."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No store in the south region has customer satisfaction below 3.6."""
    subset = df[df["region"] == "south"]
    condition = subset["customer_satisfaction"] >= 3.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} south stores have satisfaction >=3.6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} south store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All stores with transactions above 2500 have average basket size above 60."""
    subset = df[df["transactions"] > 2500]
    condition = subset["avg_basket_size"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑transaction stores have basket size >60."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a store's average basket size is below 50, then its customer satisfaction is at least 4.1."""
    subset = df[df["avg_basket_size"] < 50]
    condition = subset["customer_satisfaction"] >= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑basket stores meet satisfaction >=4.1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No store has monthly sales exceeding 200k."""
    condition = df["monthly_sales_k"] <= 200
    truth = condition.all()
    if truth:
        expl = "All stores have sales <=200k."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) exceed 200k (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most stores have staff count of 20 or fewer."""
    condition = df["staff_count"] <= 20
    count = condition.sum()
    total = len(df)
    truth = count > total / 2
    expl = f"{count}/{total} stores have staff <=20."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a store is in the east region, then its average basket size is between 60 and 63.5."""
    subset = df[df["region"] == "east"]
    condition = subset["avg_basket_size"].between(60, 63.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} east stores satisfy the basket size range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} east store(s) violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All stores with customer satisfaction of 3.9 have monthly sales between 98.9k and 144.2k."""
    subset = df[df["customer_satisfaction"] == 3.9]
    condition = subset["monthly_sales_k"].between(98.9, 144.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with satisfaction 3.9 meet the sales range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store with average basket size exactly 63.4."""
    subset = df[df["avg_basket_size"] == 63.4]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching store(s)." if truth else "No store has basket size exactly 63.4."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a store's monthly sales are above 150k, then its customer satisfaction is at least 4.0."""
    subset = df[df["monthly_sales_k"] > 150]
    condition = subset["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑sales stores have satisfaction >=4.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No store in the north region has average basket size above 64."""
    subset = df[df["region"] == "north"]
    condition = subset["avg_basket_size"] <= 64
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} north stores have basket size <=64."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} north store(s) violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores with staff count of 20 have customer satisfaction of at least 3.9."""
    subset = df[df["staff_count"] == 20]
    condition = subset["customer_satisfaction"] >= 3.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 20 staff meet satisfaction >=3.9."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one store with monthly sales exactly 125.6k."""
    subset = df[df["monthly_sales_k"] == 125.6]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching store(s)." if truth else "No store has sales exactly 125.6k."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one store with staff count of 26."""
    subset = df[df["staff_count"] == 26]
    truth = not subset.empty
    expl = f"Found {len(subset)} matching store(s)." if truth else "No store has staff count 26."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a store is in the west region, then its customer satisfaction is at most 4.1."""
    subset = df[df["region"] == "west"]
    condition = subset["customer_satisfaction"] <= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} west stores have satisfaction <=4.1."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} west store(s) violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_62.csv")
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
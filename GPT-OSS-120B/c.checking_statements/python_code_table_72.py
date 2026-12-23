import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """All west region stores have monthly sales of at least 111.0 thousand dollars."""
    subset = df[df["region"] == "west"]
    condition = subset["monthly_sales_k"] >= 111.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} west stores meet the sales threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} west stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """No east region store has a customer satisfaction rating below 3.8."""
    subset = df[df["region"] == "east"]
    condition = subset["customer_satisfaction"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} east stores have satisfaction ≥3.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} east stores violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """There exists at least one store with average basket size above 62.0."""
    condition = df["avg_basket_size"] > 62.0
    truth = condition.any()
    if truth:
        viol = df[condition].iloc[0]
        expl = f"Store {viol['store_id']} has avg basket size {viol['avg_basket_size']}."
    else:
        expl = "No store exceeds avg basket size 62.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """All stores with staff count of 26 have monthly sales above 138.0."""
    subset = df[df["staff_count"] == 26]
    condition = subset["monthly_sales_k"] > 138.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 26 staff exceed sales 138.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores with 26 staff violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """Most stores have average basket size greater than 54.0."""
    condition = df["avg_basket_size"] > 54.0
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} stores satisfy (>54.0)."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """If a store is in the north region, then its monthly sales are at least 110.1 thousand dollars."""
    subset = df[df["region"] == "north"]
    condition = subset["monthly_sales_k"] >= 110.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} north stores meet the sales threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} north stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """No store with customer satisfaction of 4.6 has an average basket size below 54.0."""
    subset = df[df["customer_satisfaction"] == 4.6]
    condition = subset["avg_basket_size"] >= 54.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with satisfaction 4.6 meet basket size ≥54.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores with satisfaction 4.6 violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """All stores with monthly sales above 170.0 thousand dollars have customer satisfaction of 4.0 or higher."""
    subset = df[df["monthly_sales_k"] > 170.0]
    condition = subset["customer_satisfaction"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑sales stores have satisfaction ≥4.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} high‑sales stores violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """There exists at least one west region store with transactions exceeding 2700."""
    subset = df[df["region"] == "west"]
    condition = subset["transactions"] > 2700
    truth = condition.any()
    if truth:
        viol = subset[condition].iloc[0]
        expl = f"Store {viol['store_id']} has {viol['transactions']} transactions."
    else:
        expl = "No west store exceeds 2700 transactions."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """All stores with staff count of 10 have customer satisfaction of 4.4."""
    subset = df[df["staff_count"] == 10]
    condition = subset["customer_satisfaction"] == 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with 10 staff have satisfaction 4.4."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores with 10 staff violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """No east region store has monthly sales exceeding 130.0 thousand dollars."""
    subset = df[df["region"] == "east"]
    condition = subset["monthly_sales_k"] <= 130.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} east stores have sales ≤130.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} east stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """Most west region stores have customer satisfaction of at least 4.3."""
    subset = df[df["region"] == "west"]
    condition = subset["customer_satisfaction"] >= 4.3
    count_true = condition.sum()
    total = len(subset)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} west stores satisfy (≥4.3)."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """If a store's average basket size is above 62, then its customer satisfaction is at least 4.5."""
    subset = df[df["avg_basket_size"] > 62.0]
    condition = subset["customer_satisfaction"] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} stores with basket >62 have satisfaction ≥4.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """There exists at least one store with staff count of 24 or more and customer satisfaction below 4.0."""
    condition = (df["staff_count"] >= 24) & (df["customer_satisfaction"] < 4.0)
    truth = condition.any()
    if truth:
        viol = df[condition].iloc[0]
        expl = f"Store {viol['store_id']} has staff {viol['staff_count']} and satisfaction {viol['customer_satisfaction']}."
    else:
        expl = "No store meets both criteria."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """All south region stores have average basket size of at least 59.0."""
    subset = df[df["region"] == "south"]
    condition = subset["avg_basket_size"] >= 59.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} south stores meet basket size ≥59.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} south stores violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """No store with transactions below 1500 has monthly sales above 115.0."""
    subset = df[df["transactions"] < 1500]
    condition = subset["monthly_sales_k"] <= 115.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑transaction stores have sales ≤115.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} stores violate (sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """Most stores have customer satisfaction of 4.2 or higher."""
    condition = df["customer_satisfaction"] >= 4.2
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} stores satisfy (≥4.2)."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """All stores with monthly sales below 100 have average basket size above 55.0."""
    subset = df[df["monthly_sales_k"] < 100.0]
    condition = subset["avg_basket_size"] > 55.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑sales stores meet basket size >55.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} low‑sales stores violate (basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """If a store is in the north region, then its staff count is at least 11."""
    subset = df[df["region"] == "north"]
    condition = subset["staff_count"] >= 11
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} north stores have staff ≥11."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} north stores violate (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """There exists at least one store with customer satisfaction of 3.7."""
    condition = df["customer_satisfaction"] == 3.7
    truth = condition.any()
    if truth:
        viol = df[condition].iloc[0]
        expl = f"Store {viol['store_id']} has satisfaction 3.7."
    else:
        expl = "No store has satisfaction exactly 3.7."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_72.csv")
    # Convert numeric columns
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
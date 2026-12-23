import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """All stores in the east region have customer satisfaction of at least 3.9."""
    east = df[df["region"] == "east"]
    condition = east["customer_satisfaction"] >= 3.9
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores satisfy the condition."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate (satisfaction values: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """Most stores have an average basket size greater than 50."""
    condition = df["avg_basket_size"] > 50
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} stores ({count_true/total:.1%}) have basket size > 50."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """There exists at least one store with staff count 25 and monthly sales above 150."""
    condition = (df["staff_count"] == 25) & (df["monthly_sales_k"] > 150)
    truth = condition.any()
    if truth:
        expl = "At least one store meets both criteria."
    else:
        expl = "No store has staff_count == 25 and monthly_sales_k > 150."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """If a store has customer satisfaction of 4.7, then its monthly sales are below 100."""
    subset = df[df["customer_satisfaction"] == 4.7]
    if subset.empty:
        truth = True
        expl = "No store with satisfaction 4.7, condition vacuously true."
    else:
        condition = subset["monthly_sales_k"] < 100
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} store(s) with satisfaction 4.7 have sales < 100."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """All stores with staff count at least 25 have monthly sales above 145."""
    subset = df[df["staff_count"] >= 25]
    if subset.empty:
        truth = True
        expl = "No store with staff_count >= 25, condition vacuously true."
    else:
        condition = subset["monthly_sales_k"] > 145
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} qualifying stores have sales > 145."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """No store in the south region has an average basket size below 49."""
    south = df[df["region"] == "south"]
    condition = south["avg_basket_size"] >= 49
    truth = condition.all()
    if truth:
        expl = f"All {len(south)} south stores have basket size >= 49."
    else:
        viol = south[~condition]
        expl = f"{len(viol)} south store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """The store with the highest monthly sales (173.7) is in the west region and has a staff count of 17."""
    max_sales = df["monthly_sales_k"].max()
    target = df[df["monthly_sales_k"] == max_sales]
    truth = (abs(max_sales - 173.7) < 1e-6) and (target["region"] == "west").all() and (target["staff_count"] == 17).all()
    if truth:
        expl = f"Highest sales = {max_sales} in west with staff 17."
    else:
        expl = f"Highest sales = {max_sales}. Expected 173.7 in west with staff 17; found regions {target['region'].unique().tolist()}, staff counts {target['staff_count'].unique().tolist()}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """Stores with customer satisfaction of 3.7 appear in three different regions."""
    subset = df[df["customer_satisfaction"] == 3.7]
    regions = subset["region"].unique()
    truth = len(regions) == 3
    expl = f"Found {len(regions)} region(s): {regions.tolist()}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """Most stores have customer satisfaction of 4.0 or higher."""
    condition = df["customer_satisfaction"] >= 4.0
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} stores ({count_true/total:.1%}) have satisfaction >= 4.0."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """All west stores have an average basket size below 62."""
    west = df[df["region"] == "west"]
    condition = west["avg_basket_size"] < 62
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores satisfy basket size < 62."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """If a store’s transactions exceed 2500, then its average basket size is at least 53."""
    subset = df[df["transactions"] > 2500]
    if subset.empty:
        truth = True
        expl = "No store exceeds 2500 transactions; condition vacuously true."
    else:
        condition = subset["avg_basket_size"] >= 53
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} qualifying stores have basket size >= 53."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (basket sizes: {viol['avg_basket_size'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """There exists at least one store with monthly sales above 160 and customer satisfaction of 4.0 or higher."""
    condition = (df["monthly_sales_k"] > 160) & (df["customer_satisfaction"] >= 4.0)
    truth = condition.any()
    if truth:
        expl = "At least one store meets both criteria."
    else:
        expl = "No store satisfies both sales > 160 and satisfaction >= 4.0."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """All stores with an average basket size above 64 have customer satisfaction of at least 4.2."""
    subset = df[df["avg_basket_size"] > 64]
    if subset.empty:
        truth = True
        expl = "No store with basket size > 64; condition vacuously true."
    else:
        condition = subset["customer_satisfaction"] >= 4.2
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} qualifying stores have satisfaction >= 4.2."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (satisfaction: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """The average monthly sales of east region stores is above 150."""
    east = df[df["region"] == "east"]
    if east.empty:
        truth = False
        expl = "No east region stores to compute average."
    else:
        avg_sales = east["monthly_sales_k"].mean()
        truth = avg_sales > 150
        expl = f"Average sales = {avg_sales:.2f}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """A store with the highest staff count (25) in the north region has customer satisfaction of 4.2."""
    max_staff = df["staff_count"].max()
    north_max = df[(df["region"] == "north") & (df["staff_count"] == max_staff)]
    if north_max.empty:
        truth = False
        expl = f"No north store with staff count {max_staff}."
    else:
        condition = north_max["customer_satisfaction"] == 4.2
        truth = condition.all()
        if truth:
            expl = f"All {len(north_max)} qualifying north store(s) have satisfaction 4.2."
        else:
            viol = north_max[~condition]
            expl = f"{len(viol)} store(s) violate (satisfaction: {viol['customer_satisfaction'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """Most stores have more than 1800 transactions."""
    condition = df["transactions"] > 1800
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} stores ({count_true/total:.1%}) have transactions > 1800."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """No store in the east region has monthly sales below 147."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] >= 147
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have sales >= 147."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate (sales: {viol['monthly_sales_k'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """If a store’s customer satisfaction is 3.7, then its staff count is at most 17."""
    subset = df[df["customer_satisfaction"] == 3.7]
    if subset.empty:
        truth = True
        expl = "No store with satisfaction 3.7; condition vacuously true."
    else:
        condition = subset["staff_count"] <= 17
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} qualifying stores have staff_count <= 17."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (staff counts: {viol['staff_count'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """There exists at least one store in each region with customer satisfaction of 4.2 or higher."""
    regions = df["region"].unique()
    missing = []
    for reg in regions:
        if not ((df["region"] == reg) & (df["customer_satisfaction"] >= 4.2)).any():
            missing.append(reg)
    truth = len(missing) == 0
    if truth:
        expl = f"All regions ({regions.tolist()}) have at least one qualifying store."
    else:
        expl = f"Regions missing qualifying store: {missing}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """All stores with monthly sales above 150 have a staff count of at least 16."""
    subset = df[df["monthly_sales_k"] > 150]
    if subset.empty:
        truth = True
        expl = "No store with sales > 150; condition vacuously true."
    else:
        condition = subset["staff_count"] >= 16
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} qualifying stores have staff_count >= 16."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} store(s) violate (staff counts: {viol['staff_count'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_2.csv")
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
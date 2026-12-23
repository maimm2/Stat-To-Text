import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All stores in the west region have monthly sales greater than 100k."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have monthly sales > 100k."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All stores in the east region have monthly sales less than 200k."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have monthly sales < 200k."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one store with customer satisfaction of 4.8."""
    exists = (df["customer_satisfaction"] == 4.8).any()
    if exists:
        count = df[df["customer_satisfaction"] == 4.8].shape[0]
        expl = f"{count} store(s) have customer satisfaction of 4.8."
    else:
        expl = "No store has customer satisfaction of 4.8."
    return exists, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one store with staff count of 10."""
    exists = (df["staff_count"] == 10).any()
    if exists:
        count = df[df["staff_count"] == 10].shape[0]
        expl = f"{count} store(s) have staff count of 10."
    else:
        expl = "No store has staff count of 10."
    return exists, expl

def stmt_5(df: pd.DataFrame):
    """5. Most stores have customer satisfaction above 4.0."""
    total = len(df)
    above = (df["customer_satisfaction"] > 4.0).sum()
    truth = above > total / 2
    if truth:
        expl = f"{above} out of {total} stores have customer satisfaction > 4.0."
    else:
        expl = f"Only {above} out of {total} stores have customer satisfaction > 4.0."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No store has monthly sales below 90k."""
    condition = df["monthly_sales_k"] >= 90
    truth = condition.all()
    if truth:
        expl = "All stores have monthly sales >= 90k."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have monthly sales below 90k."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store has staff count greater than 20, then its monthly sales are above 100k."""
    antecedent = df["staff_count"] > 20
    consequent = df["monthly_sales_k"] > 100
    truth = (~antecedent | consequent).all()
    if truth:
        expl = "All stores with staff count > 20 have monthly sales > 100k."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} store(s) have staff count > 20 but monthly sales <= 100k."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a store is in the north region, then its average basket size is at least 50.0."""
    north = df[df["region"] == "north"]
    condition = north["avg_basket_size"] >= 50.0
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have avg basket size >= 50.0."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate the rule."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All stores with customer satisfaction of 3.6 have monthly sales above 170k."""
    cs_36 = df[df["customer_satisfaction"] == 3.6]
    condition = cs_36["monthly_sales_k"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(cs_36)} stores with CS 3.6 have monthly sales > 170k."
    else:
        viol = cs_36[~condition]
        expl = f"{len(viol)} store(s) with CS 3.6 have monthly sales <= 170k."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one store with transactions exceeding 2600."""
    exists = (df["transactions"] > 2600).any()
    if exists:
        count = df[df["transactions"] > 2600].shape[0]
        expl = f"{count} store(s) have transactions > 2600."
    else:
        expl = "No store has transactions exceeding 2600."
    return exists, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores with avg_basket_size above 65 have staff count less than 25."""
    high_basket = df[df["avg_basket_size"] > 65]
    condition = high_basket["staff_count"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(high_basket)} stores with avg basket > 65 have staff count < 25."
    else:
        viol = high_basket[~condition]
        expl = f"{len(viol)} store(s) with avg basket > 65 have staff count >= 25."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All west stores have staff count at least 13."""
    west = df[df["region"] == "west"]
    condition = west["staff_count"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have staff count >= 13."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) have staff count < 13."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All east stores have avg_basket_size between 50 and 65."""
    east = df[df["region"] == "east"]
    condition = east["avg_basket_size"].between(50, 65, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have avg basket size between 50 and 65."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) have avg basket size outside 50-65."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one store with monthly sales between 170k and 180k."""
    exists = df["monthly_sales_k"].between(170, 180, inclusive="both").any()
    if exists:
        count = df[df["monthly_sales_k"].between(170, 180, inclusive="both")].shape[0]
        expl = f"{count} store(s) have monthly sales between 170k and 180k."
    else:
        expl = "No store has monthly sales between 170k and 180k."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. No store has avg_basket_size below 49.0."""
    condition = df["avg_basket_size"] >= 49.0
    truth = condition.all()
    if truth:
        expl = "All stores have avg basket size >= 49.0."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have avg basket size < 49.0."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a store has monthly sales above 170k, then its staff count is at least 13."""
    antecedent = df["monthly_sales_k"] > 170
    consequent = df["staff_count"] >= 13
    truth = (~antecedent | consequent).all()
    if truth:
        expl = "All stores with monthly sales > 170k have staff count >= 13."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} store(s) have monthly sales > 170k but staff count < 13."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a store has avg_basket_size below 55, then its monthly sales are above 90k."""
    antecedent = df["avg_basket_size"] < 55
    consequent = df["monthly_sales_k"] > 90
    truth = (~antecedent | consequent).all()
    if truth:
        expl = "All stores with avg basket size < 55 have monthly sales > 90k."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} store(s) have avg basket size < 55 but monthly sales <= 90k."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All stores with staff count less than 15 have monthly sales above 90k."""
    low_staff = df[df["staff_count"] < 15]
    condition = low_staff["monthly_sales_k"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(low_staff)} stores with staff count < 15 have monthly sales > 90k."
    else:
        viol = low_staff[~condition]
        expl = f"{len(viol)} store(s) with staff count < 15 have monthly sales <= 90k."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No store has customer satisfaction below 3.5."""
    condition = df["customer_satisfaction"] >= 3.5
    truth = condition.all()
    if truth:
        expl = "All stores have customer satisfaction >= 3.5."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have customer satisfaction < 3.5."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one store with avg_basket_size below 55 and staff count above 20."""
    exists = ((df["avg_basket_size"] < 55) & (df["staff_count"] > 20)).any()
    if exists:
        count = df[(df["avg_basket_size"] < 55) & (df["staff_count"] > 20)].shape[0]
        expl = f"{count} store(s) have avg basket size < 55 and staff count > 20."
    else:
        expl = "No store has avg basket size < 55 and staff count > 20."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_82.csv")

    # Convert numeric columns
    for col in df.columns:
        if col not in ["store_id", "region"]:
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
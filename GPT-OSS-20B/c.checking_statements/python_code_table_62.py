import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All west stores have monthly sales between 98.9 and 125.6 thousand dollars."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"].between(98.9, 125.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have monthly sales between 98.9 and 125.6 thousand dollars."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All east stores have monthly sales at least 78.1 thousand dollars."""
    east = df[df["region"] == "east"]
    condition = east["monthly_sales_k"] >= 78.1
    truth = condition.all()
    if truth:
        expl = f"All {len(east)} east stores have monthly sales >= 78.1 thousand dollars."
    else:
        viol = east[~condition]
        expl = f"{len(viol)} east store(s) violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one store with customer satisfaction of 4.8."""
    matches = df[df["customer_satisfaction"] == 4.8]
    truth = not matches.empty
    if truth:
        expl = f"Found {len(matches)} store(s) with customer satisfaction 4.8."
    else:
        expl = "No store has customer satisfaction of 4.8."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most stores have staff count greater than 15."""
    total = len(df)
    count = (df["staff_count"] > 15).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} stores have staff count > 15, which is more than half."
    else:
        expl = f"{count} out of {total} stores have staff count > 15, which is not more than half."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No store has customer satisfaction below 3.6."""
    condition = df["customer_satisfaction"] >= 3.6
    truth = condition.all()
    if truth:
        expl = "All stores have customer satisfaction >= 3.6."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have customer satisfaction below 3.6 (values: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a store is in the west region, then its monthly sales are at most 125.6 thousand dollars."""
    west = df[df["region"] == "west"]
    condition = west["monthly_sales_k"] <= 125.6
    truth = condition.all()
    if truth:
        expl = f"All {len(west)} west stores have monthly sales <= 125.6 thousand dollars."
    else:
        viol = west[~condition]
        expl = f"{len(viol)} west store(s) violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a store has staff count greater than 20, then its customer satisfaction is at least 3.6."""
    antecedent = df[df["staff_count"] > 20]
    consequent = antecedent["customer_satisfaction"] >= 3.6
    truth = consequent.all()
    if truth:
        expl = f"All {len(antecedent)} stores with staff count > 20 have customer satisfaction >= 3.6."
    else:
        viol = antecedent[~consequent]
        expl = f"{len(viol)} store(s) with staff count > 20 violate the rule (customer satisfaction: {', '.join(map(str, viol['customer_satisfaction'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All north stores have monthly sales above 70 thousand dollars."""
    north = df[df["region"] == "north"]
    condition = north["monthly_sales_k"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(north)} north stores have monthly sales > 70 thousand dollars."
    else:
        viol = north[~condition]
        expl = f"{len(viol)} north store(s) violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one store with transactions of 1747."""
    matches = df[df["transactions"] == 1747]
    truth = not matches.empty
    if truth:
        expl = f"Found {len(matches)} store(s) with 1747 transactions."
    else:
        expl = "No store has 1747 transactions."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All stores with avg basket size above 60 have staff count at least 11."""
    antecedent = df[df["avg_basket_size"] > 60]
    condition = antecedent["staff_count"] >= 11
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with avg basket size > 60 have staff count >= 11."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with avg basket size > 60 violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All stores with staff count less than 12 have monthly sales below 120 thousand dollars."""
    antecedent = df[df["staff_count"] < 12]
    condition = antecedent["monthly_sales_k"] < 120
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with staff count < 12 have monthly sales < 120 thousand dollars."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with staff count < 12 violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All stores with customer satisfaction above 4.5 have staff count at least 16."""
    antecedent = df[df["customer_satisfaction"] > 4.5]
    condition = antecedent["staff_count"] >= 16
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with customer satisfaction > 4.5 have staff count >= 16."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with customer satisfaction > 4.5 violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most stores have customer satisfaction above 3.8."""
    total = len(df)
    count = (df["customer_satisfaction"] > 3.8).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} stores have customer satisfaction > 3.8, which is more than half."
    else:
        expl = f"{count} out of {total} stores have customer satisfaction > 3.8, which is not more than half."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All stores with avg basket size below 60 have monthly sales below 180 thousand dollars."""
    antecedent = df[df["avg_basket_size"] < 60]
    condition = antecedent["monthly_sales_k"] < 180
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with avg basket size < 60 have monthly sales < 180 thousand dollars."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with avg basket size < 60 violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All stores with staff count above 20 have transactions above 1700."""
    antecedent = df[df["staff_count"] > 20]
    condition = antecedent["transactions"] > 1700
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with staff count > 20 have transactions > 1700."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with staff count > 20 violate the rule (transactions: {', '.join(map(str, viol['transactions'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one store with avg basket size of 49.1."""
    matches = df[df["avg_basket_size"] == 49.1]
    truth = not matches.empty
    if truth:
        expl = f"Found {len(matches)} store(s) with avg basket size 49.1."
    else:
        expl = "No store has avg basket size of 49.1."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All stores with monthly sales below 100 thousand dollars have staff count less than 20."""
    antecedent = df[df["monthly_sales_k"] < 100]
    condition = antecedent["staff_count"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with monthly sales < 100 thousand dollars have staff count < 20."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with monthly sales < 100 thousand dollars violate the rule (staff count: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No store has staff count below 11."""
    condition = df["staff_count"] >= 11
    truth = condition.all()
    if truth:
        expl = "All stores have staff count >= 11."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} store(s) have staff count below 11 (values: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All stores with avg basket size above 60 have monthly sales above 70 thousand dollars."""
    antecedent = df[df["avg_basket_size"] > 60]
    condition = antecedent["monthly_sales_k"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with avg basket size > 60 have monthly sales > 70 thousand dollars."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with avg basket size > 60 violate the rule (monthly sales: {', '.join(map(str, viol['monthly_sales_k'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All stores with staff count above 20 have avg basket size below 65."""
    antecedent = df[df["staff_count"] > 20]
    condition = antecedent["avg_basket_size"] < 65
    truth = condition.all()
    if truth:
        expl = f"All {len(antecedent)} stores with staff count > 20 have avg basket size < 65."
    else:
        viol = antecedent[~condition]
        expl = f"{len(viol)} store(s) with staff count > 20 violate the rule (avg basket size: {', '.join(map(str, viol['avg_basket_size'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_62.csv")
    # Convert numeric columns
    for col in df.columns:
        if col != "region":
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
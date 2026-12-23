import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All Denver hotels have occupancy rates below 78%."""
    denver = df[df["city"] == "Denver"]
    condition = denver["occupancy_rate"] < 78
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} Denver hotels violate the condition."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All Denver hotels have staff counts above 35."""
    denver = df[df["city"] == "Denver"]
    condition = denver["staff_count"] > 35
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} Denver hotels violate the condition."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All Denver hotels have cancellation rates below 10%."""
    denver = df[df["city"] == "Denver"]
    condition = denver["cancellation_rate"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} Denver hotels violate the condition."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All Denver hotels have average nightly rates above $170.00."""
    denver = df[df["city"] == "Denver"]
    condition = denver["avg_nightly_rate"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} Denver hotels violate the condition."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All Denver hotels have bookings months above 700."""
    denver = df[df["city"] == "Denver"]
    condition = denver["bookings_month"] > 700
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} Denver hotels violate the condition."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All Phoenix hotels have average nightly rates above $140.00."""
    phoenix = df[df["city"] == "Phoenix"]
    condition = phoenix["avg_nightly_rate"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(phoenix)} Phoenix hotels satisfy the condition."
    else:
        viol = phoenix[~condition]
        expl = f"{len(viol)} Phoenix hotels violate the condition."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All star 5 hotels have average nightly rates above $170.00."""
    star5 = df[df["star_level"] == 5]
    condition = star5["avg_nightly_rate"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(star5)} star 5 hotels satisfy the condition."
    else:
        viol = star5[~condition]
        expl = f"{len(viol)} star 5 hotels violate the condition."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All star 3 hotels have cancellation rates below 15%."""
    star3 = df[df["star_level"] == 3]
    condition = star3["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(star3)} star 3 hotels satisfy the condition."
    else:
        viol = star3[~condition]
        expl = f"{len(viol)} star 3 hotels violate the condition."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All star 4 hotels have occupancy rates above 65%."""
    star4 = df[df["star_level"] == 4]
    condition = star4["occupancy_rate"] > 65
    truth = condition.all()
    if truth:
        expl = f"All {len(star4)} star 4 hotels satisfy the condition."
    else:
        viol = star4[~condition]
        expl = f"{len(viol)} star 4 hotels violate the condition."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels with average nightly rates below $120.00 have occupancy rates above 70%."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["occupancy_rate"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < $120 satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels with avg nightly rate < $120 violate the condition."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels with average nightly rates below $120.00 have cancellation rates below 15%."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < $120 satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels with avg nightly rate < $120 violate the condition."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels with average nightly rates above $170.00 have bookings months above 700."""
    subset = df[df["avg_nightly_rate"] > 170]
    condition = subset["bookings_month"] > 700
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > $170 satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels with avg nightly rate > $170 violate the condition."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels with staff counts above 40 have average nightly rates above $170.00."""
    subset = df[df["staff_count"] > 40]
    condition = subset["avg_nightly_rate"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff count > 40 satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels with staff count > 40 violate the condition."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels in Boston have occupancy rates at most 78.3%."""
    boston = df[df["city"] == "Boston"]
    condition = boston["occupancy_rate"] <= 78.3
    truth = condition.all()
    if truth:
        expl = f"All {len(boston)} Boston hotels satisfy the condition."
    else:
        viol = boston[~condition]
        expl = f"{len(viol)} Boston hotels violate the condition."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels in Chicago have cancellation rates at most 14.1%."""
    chicago = df[df["city"] == "Chicago"]
    condition = chicago["cancellation_rate"] <= 14.1
    truth = condition.all()
    if truth:
        expl = f"All {len(chicago)} Chicago hotels satisfy the condition."
    else:
        viol = chicago[~condition]
        expl = f"{len(viol)} Chicago hotels violate the condition."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one hotel with cancellation rate above 15%."""
    exists = (df["cancellation_rate"] > 15).any()
    if exists:
        count = df[df["cancellation_rate"] > 15].shape[0]
        expl = f"{count} hotel(s) have cancellation rate > 15%."
    else:
        expl = "No hotel has cancellation rate > 15%."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one hotel with staff count exactly 46."""
    exists = (df["staff_count"] == 46).any()
    if exists:
        count = df[df["staff_count"] == 46].shape[0]
        expl = f"{count} hotel(s) have staff count exactly 46."
    else:
        expl = "No hotel has staff count exactly 46."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. Most star 4 hotels have cancellation rates below 12%."""
    star4 = df[df["star_level"] == 4]
    if star4.empty:
        truth = True
        expl = "No star 4 hotels to evaluate; vacuously true."
    else:
        below = star4["cancellation_rate"] < 12
        proportion = below.mean()
        truth = proportion > 0.5
        if truth:
            expl = f"{proportion*100:.1f}% of star 4 hotels have cancellation rate < 12%."
        else:
            expl = f"{proportion*100:.1f}% of star 4 hotels have cancellation rate < 12%."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No hotel has occupancy rate above 90%."""
    exists = (df["occupancy_rate"] > 90).any()
    truth = not exists
    if truth:
        expl = "No hotel has occupancy rate > 90%."
    else:
        viol = df[df["occupancy_rate"] > 90]
        expl = f"{viol.shape[0]} hotel(s) have occupancy rate > 90%."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel is in Atlanta, then its star level is at most 4."""
    atlanta = df[df["city"] == "Atlanta"]
    condition = atlanta["star_level"] <= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(atlanta)} Atlanta hotels satisfy the condition."
    else:
        viol = atlanta[~condition]
        expl = f"{len(viol)} Atlanta hotels violate the condition."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_95.csv")

    # Convert numeric columns
    numeric_cols = ["occupancy_rate", "avg_nightly_rate", "bookings_month",
                    "cancellation_rate", "staff_count", "star_level"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14),
        (15, stmt_15), (16, stmt_16), (17, stmt_17), (18, stmt_18),
        (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
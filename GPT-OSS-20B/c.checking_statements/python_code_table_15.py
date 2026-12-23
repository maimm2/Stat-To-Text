import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All Seattle hotels have average nightly rates below $130."""
    seattle = df[df["city"] == "Seattle"]
    condition = seattle["avg_nightly_rate"] < 130
    truth = condition.all()
    if truth:
        expl = f"All {len(seattle)} Seattle hotels have avg nightly rate below 130."
    else:
        viol = seattle[~condition]
        expl = f"{len(viol)} Seattle hotels violate the rule (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All Dallas hotels have occupancy rates below 86%."""
    dallas = df[df["city"] == "Dallas"]
    condition = dallas["occupancy_rate"] < 86
    truth = condition.all()
    if truth:
        expl = f"All {len(dallas)} Dallas hotels have occupancy rate below 86%."
    else:
        viol = dallas[~condition]
        expl = f"{len(viol)} Dallas hotels violate the rule (occupancy: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All hotels with average nightly rates below $120 have occupancy rates above 70%."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["occupancy_rate"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < 120 have occupancy > 70%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (occupancy: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All hotels with average nightly rates below $120 have staff counts above 25."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["staff_count"] > 25
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < 120 have staff > 25."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All hotels with average nightly rates below $120 have cancellation rates below 15%."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < 120 have cancellation < 15%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (cancellation: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels with average nightly rates below $120 have star levels of 3 or 4."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["star_level"].isin([3, 4])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < 120 have star level 3 or 4."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with average nightly rates below $120 have bookings_month below 900."""
    subset = df[df["avg_nightly_rate"] < 120]
    condition = subset["bookings_month"] < 900
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate < 120 have bookings_month < 900."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (bookings_month: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hotels with average nightly rates above $200 have cancellation rates below 15%."""
    subset = df[df["avg_nightly_rate"] > 200]
    condition = subset["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 200 have cancellation < 15%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (cancellation: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All hotels with average nightly rates above $200 have fewer than 50 staff members."""
    subset = df[df["avg_nightly_rate"] > 200]
    condition = subset["staff_count"] < 50
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 200 have staff < 50."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels with average nightly rates above $200 have staff counts above 20."""
    subset = df[df["avg_nightly_rate"] > 200]
    condition = subset["staff_count"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 200 have staff > 20."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels with average nightly rates above $190 have fewer than 50 staff members."""
    subset = df[df["avg_nightly_rate"] > 190]
    condition = subset["staff_count"] < 50
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 190 have staff < 50."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels with average nightly rates above $190 have staff counts above 20."""
    subset = df[df["avg_nightly_rate"] > 190]
    condition = subset["staff_count"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 190 have staff > 20."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels with average nightly rates above $190 have staff counts between 20 and 50."""
    subset = df[df["avg_nightly_rate"] > 190]
    condition = subset["staff_count"].between(20, 50, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with avg nightly rate > 190 have staff between 20 and 50."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels with bookings_month above 900 have staff counts below 50."""
    subset = df[df["bookings_month"] > 900]
    condition = subset["staff_count"] < 50
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with bookings_month > 900 have staff < 50."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels with bookings_month above 900 have staff counts above 20."""
    subset = df[df["bookings_month"] > 900]
    condition = subset["staff_count"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with bookings_month > 900 have staff > 20."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All hotels with bookings_month above 900 have staff counts between 20 and 50."""
    subset = df[df["bookings_month"] > 900]
    condition = subset["staff_count"].between(20, 50, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with bookings_month > 900 have staff between 20 and 50."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels with star_level 3 have staff counts below 40."""
    subset = df[df["star_level"] == 3]
    condition = subset["staff_count"] < 40
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} star_level 3 hotels have staff < 40."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} star_level 3 hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All hotels with star_level 3 have bookings_month below 900."""
    subset = df[df["star_level"] == 3]
    condition = subset["bookings_month"] < 900
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} star_level 3 hotels have bookings_month < 900."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} star_level 3 hotels violate the rule (bookings_month: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels with star_level 5 have staff counts above 20."""
    subset = df[df["star_level"] == 5]
    condition = subset["staff_count"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} star_level 5 hotels have staff > 20."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} star_level 5 hotels violate the rule (staff: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with more than 45 staff members have cancellation rates below 15%."""
    subset = df[df["staff_count"] > 45]
    condition = subset["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff > 45 have cancellation < 15%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate the rule (cancellation: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_15.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["city", "hotel_id"]:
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
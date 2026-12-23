import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in Austin have a star level of 5."""
    austin = df[df["city"] == "Austin"]
    if austin.empty:
        return True, "No hotels in Austin, condition vacuously satisfied."
    truth = (austin["star_level"] == 5).all()
    if truth:
        return True, f"All {len(austin)} Austin hotels have star level 5."
    viol = austin[~(austin["star_level"] == 5)]
    return False, f"{len(viol)} Austin hotels violate the rule (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."

def stmt_2(df: pd.DataFrame):
    """2. All hotels in Chicago have a star level of either 3, 4, or 5."""
    chicago = df[df["city"] == "Chicago"]
    if chicago.empty:
        return True, "No hotels in Chicago, condition vacuously satisfied."
    truth = chicago["star_level"].isin([3,4,5]).all()
    if truth:
        return True, f"All {len(chicago)} Chicago hotels have star level 3, 4, or 5."
    viol = chicago[~chicago["star_level"].isin([3,4,5])]
    return False, f"{len(viol)} Chicago hotels violate the rule (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one hotel with an occupancy rate above 80%."""
    truth = (df["occupancy_rate"] > 80).any()
    if truth:
        count = df[df["occupancy_rate"] > 80].shape[0]
        return True, f"{count} hotel(s) have occupancy rate above 80%."
    return False, "No hotel has occupancy rate above 80%."

def stmt_4(df: pd.DataFrame):
    """4. Most hotels have a cancellation rate below 12%."""
    total = len(df)
    below_12 = (df["cancellation_rate"] < 12).sum()
    proportion = below_12 / total if total else 0
    truth = proportion > 0.5
    if truth:
        return True, f"{below_12} out of {total} hotels ({proportion*100:.1f}%) have cancellation rate below 12%."
    return False, f"{below_12} out of {total} hotels ({proportion*100:.1f}%) have cancellation rate below 12%."

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one hotel with a staff count over 40."""
    truth = (df["staff_count"] > 40).any()
    if truth:
        count = df[df["staff_count"] > 40].shape[0]
        return True, f"{count} hotel(s) have staff count over 40."
    return False, "No hotel has staff count over 40."

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in Boston, then its average nightly rate is above 150."""
    boston = df[df["city"] == "Boston"]
    if boston.empty:
        return True, "No Boston hotels, condition vacuously satisfied."
    truth = (boston["avg_nightly_rate"] > 150).all()
    if truth:
        return True, f"All {len(boston)} Boston hotels have avg nightly rate above 150."
    viol = boston[~(boston["avg_nightly_rate"] > 150)]
    return False, f"{len(viol)} Boston hotels violate the rule (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."

def stmt_7(df: pd.DataFrame):
    """7. If a hotel has a cancellation rate below 10%, then its occupancy rate exceeds 70%."""
    subset = df[df["cancellation_rate"] < 10]
    if subset.empty:
        return True, "No hotels with cancellation rate below 10%, condition vacuously satisfied."
    truth = (subset["occupancy_rate"] > 70).all()
    if truth:
        return True, f"All {len(subset)} hotels with cancellation rate below 10% have occupancy rate > 70%."
    viol = subset[~(subset["occupancy_rate"] > 70)]
    return False, f"{len(viol)} hotels with cancellation rate below 10% violate the rule (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."

def stmt_8(df: pd.DataFrame):
    """8. All hotels with a staff count of 30 have an average nightly rate above 150."""
    staff30 = df[df["staff_count"] == 30]
    if staff30.empty:
        return True, "No hotels with staff count 30, condition vacuously satisfied."
    truth = (staff30["avg_nightly_rate"] > 150).all()
    if truth:
        return True, f"All {len(staff30)} hotels with staff count 30 have avg nightly rate > 150."
    viol = staff30[~(staff30["avg_nightly_rate"] > 150)]
    return False, f"{len(viol)} hotels with staff count 30 violate the rule (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."

def stmt_9(df: pd.DataFrame):
    """9. Most hotels have more than 700 bookings in the month."""
    total = len(df)
    more_700 = (df["bookings_month"] > 700).sum()
    proportion = more_700 / total if total else 0
    truth = proportion > 0.5
    if truth:
        return True, f"{more_700} out of {total} hotels ({proportion*100:.1f}%) have bookings > 700."
    return False, f"{more_700} out of {total} hotels ({proportion*100:.1f}%) have bookings > 700."

def stmt_10(df: pd.DataFrame):
    """10. No hotel has an occupancy rate below 64.1."""
    truth = (df["occupancy_rate"] >= 64.1).all()
    if truth:
        return True, "All hotels have occupancy rate >= 64.1."
    viol = df[df["occupancy_rate"] < 64.1]
    return False, f"{len(viol)} hotel(s) have occupancy rate below 64.1 (rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."

def stmt_11(df: pd.DataFrame):
    """11. All hotels in Portland have an occupancy rate above 67.0."""
    portland = df[df["city"] == "Portland"]
    if portland.empty:
        return True, "No Portland hotels, condition vacuously satisfied."
    truth = (portland["occupancy_rate"] > 67).all()
    if truth:
        return True, f"All {len(portland)} Portland hotels have occupancy rate > 67."
    viol = portland[~(portland["occupancy_rate"] > 67)]
    return False, f"{len(viol)} Portland hotels violate the rule (rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."

def stmt_12(df: pd.DataFrame):
    """12. All hotels in Phoenix have an average nightly rate between 155 and 165."""
    phoenix = df[df["city"] == "Phoenix"]
    if phoenix.empty:
        return True, "No Phoenix hotels, condition vacuously satisfied."
    truth = phoenix["avg_nightly_rate"].between(155, 165, inclusive="both").all()
    if truth:
        return True, f"All {len(phoenix)} Phoenix hotels have avg nightly rate between 155 and 165."
    viol = phoenix[~phoenix["avg_nightly_rate"].between(155, 165, inclusive="both")]
    return False, f"{len(viol)} Phoenix hotels violate the rule (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one hotel with a cancellation rate above 15%."""
    truth = (df["cancellation_rate"] > 15).any()
    if truth:
        count = df[df["cancellation_rate"] > 15].shape[0]
        return True, f"{count} hotel(s) have cancellation rate above 15%."
    return False, "No hotel has cancellation rate above 15%."

def stmt_14(df: pd.DataFrame):
    """14. If a hotel is in Dallas, then its staff count is 36."""
    dallas = df[df["city"] == "Dallas"]
    if dallas.empty:
        return True, "No Dallas hotels, condition vacuously satisfied."
    truth = (dallas["staff_count"] == 36).all()
    if truth:
        return True, f"All {len(dallas)} Dallas hotels have staff count 36."
    viol = dallas[~(dallas["staff_count"] == 36)]
    return False, f"{len(viol)} Dallas hotels violate the rule (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."

def stmt_15(df: pd.DataFrame):
    """15. If a hotel has a star level of 3 and an occupancy rate above 75, then its average nightly rate is below 200."""
    subset = df[(df["star_level"] == 3) & (df["occupancy_rate"] > 75)]
    if subset.empty:
        return True, "No hotels with star level 3 and occupancy > 75, condition vacuously satisfied."
    truth = (subset["avg_nightly_rate"] < 200).all()
    if truth:
        return True, f"All {len(subset)} hotels with star level 3 and occupancy > 75 have avg nightly rate < 200."
    viol = subset[~(subset["avg_nightly_rate"] < 200)]
    return False, f"{len(viol)} hotels violate the rule (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."

def stmt_16(df: pd.DataFrame):
    """16. All hotels with a staff count of 36 have a cancellation rate below 14."""
    staff36 = df[df["staff_count"] == 36]
    if staff36.empty:
        return True, "No hotels with staff count 36, condition vacuously satisfied."
    truth = (staff36["cancellation_rate"] < 14).all()
    if truth:
        return True, f"All {len(staff36)} hotels with staff count 36 have cancellation rate < 14."
    viol = staff36[~(staff36["cancellation_rate"] < 14)]
    return False, f"{len(viol)} hotels with staff count 36 violate the rule (cancellation rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one hotel with a bookings_month count less than 700."""
    truth = (df["bookings_month"] < 700).any()
    if truth:
        count = df[df["bookings_month"] < 700].shape[0]
        return True, f"{count} hotel(s) have bookings_month < 700."
    return False, "No hotel has bookings_month less than 700."

def stmt_18(df: pd.DataFrame):
    """18. If a hotel has more than 900 bookings in the month, then its occupancy rate exceeds 75."""
    subset = df[df["bookings_month"] > 900]
    if subset.empty:
        return True, "No hotels with bookings > 900, condition vacuously satisfied."
    truth = (subset["occupancy_rate"] > 75).all()
    if truth:
        return True, f"All {len(subset)} hotels with bookings > 900 have occupancy rate > 75."
    viol = subset[~(subset["occupancy_rate"] > 75)]
    return False, f"{len(viol)} hotels violate the rule (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."

def stmt_19(df: pd.DataFrame):
    """19. All hotels in Chicago have a staff count of 26 or 32."""
    chicago = df[df["city"] == "Chicago"]
    if chicago.empty:
        return True, "No Chicago hotels, condition vacuously satisfied."
    truth = chicago["staff_count"].isin([26,32]).all()
    if truth:
        return True, f"All {len(chicago)} Chicago hotels have staff count 26 or 32."
    viol = chicago[~chicago["staff_count"].isin([26,32])]
    return False, f"{len(viol)} Chicago hotels violate the rule (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."

def stmt_20(df: pd.DataFrame):
    """20. All hotels with a star level of 5 have a staff count of at least 28."""
    star5 = df[df["star_level"] == 5]
    if star5.empty:
        return True, "No hotels with star level 5, condition vacuously satisfied."
    truth = (star5["staff_count"] >= 28).all()
    if truth:
        return True, f"All {len(star5)} hotels with star level 5 have staff count >= 28."
    viol = star5[~(star5["staff_count"] >= 28)]
    return False, f"{len(viol)} hotels violate the rule (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_75.csv")

    # Convert numeric columns safely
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
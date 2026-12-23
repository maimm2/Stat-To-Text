import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels located in Austin have a cancellation rate of at least 11%."""
    subset = df[df["city"] == "Austin"]
    condition = subset["cancellation_rate"] >= 11
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Austin hotels satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Austin hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All hotels with an average nightly rate below 130 have a star level of 5."""
    subset = df[df["avg_nightly_rate"] < 130]
    condition = subset["star_level"] == 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cheap hotels have 5 stars."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one hotel in Miami with a cancellation rate below 10%."""
    subset = df[(df["city"] == "Miami") & (df["cancellation_rate"] < 10)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} matching hotel(s) (hotel_id(s): {', '.join(map(str, subset['hotel_id'].tolist()))})."
    else:
        expl = "No Miami hotel has cancellation rate below 10%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists a 3-star hotel with an occupancy rate above 80%."""
    subset = df[(df["star_level"] == 3) & (df["occupancy_rate"] > 80)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) (hotel_id(s): {', '.join(map(str, subset['hotel_id'].tolist()))})."
    else:
        expl = "No 3-star hotel exceeds 80% occupancy."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most hotels have an average nightly rate above 150."""
    total = len(df)
    count = (df["avg_nightly_rate"] > 150).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} hotels ({count/total:.1%}) have avg nightly rate >150."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No hotel in Portland has a star level below 5."""
    subset = df[df["city"] == "Portland"]
    condition = subset["star_level"] >= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Portland hotels have star level >=5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Portland hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a hotel has a cancellation rate of 8.7%, then its average nightly rate is either 222.0 or 145.1."""
    subset = df[df["cancellation_rate"] == 8.7]
    condition = subset["avg_nightly_rate"].isin([222.0, 145.1])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with 8.7% cancellation have allowed rates."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a hotel is in Chicago, then its star level is 5."""
    subset = df[df["city"] == "Chicago"]
    condition = subset["star_level"] == 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Chicago hotels have 5 stars."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Chicago hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel has an average nightly rate above 210, then its star level is either 3 or 4."""
    subset = df[df["avg_nightly_rate"] > 210]
    condition = subset["star_level"].isin([3, 4])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} expensive hotels have star level 3 or 4."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists a hotel with exactly 34 staff members and a star level of 5."""
    subset = df[(df["staff_count"] == 34) & (df["star_level"] == 5)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) (hotel_id(s): {', '.join(map(str, subset['hotel_id'].tolist()))})."
    else:
        expl = "No hotel matches staff count 34 with 5 stars."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a hotel in Seattle with a cancellation rate of 8.7%."""
    subset = df[(df["city"] == "Seattle") & (df["cancellation_rate"] == 8.7)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) (hotel_id(s): {', '.join(map(str, subset['hotel_id'].tolist()))})."
    else:
        expl = "No Seattle hotel has cancellation rate 8.7%."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. More hotels have a cancellation rate below 12% than have a cancellation rate of 12% or higher."""
    below = (df["cancellation_rate"] < 12).sum()
    above_eq = (df["cancellation_rate"] >= 12).sum()
    truth = below > above_eq
    expl = f"{below} hotels <12% vs {above_eq} hotels >=12%."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a hotel is in Atlanta, then its occupancy rate exceeds 74%."""
    subset = df[df["city"] == "Atlanta"]
    condition = subset["occupancy_rate"] > 74
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Atlanta hotels exceed 74% occupancy."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Atlanta hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a hotel has star level 5, then its bookings per month are at least 626."""
    subset = df[df["star_level"] == 5]
    condition = subset["bookings_month"] >= 626
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels have bookings >=626."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, bookings: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels with staff count of 34 have an average nightly rate of either 143.0, 191.4, or 209.1."""
    subset = df[df["staff_count"] == 34]
    allowed = {143.0, 191.4, 209.1}
    condition = subset["avg_nightly_rate"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with 34 staff have allowed rates."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists a hotel with an occupancy rate exactly 68.5%."""
    subset = df[df["occupancy_rate"] == 68.5]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) (hotel_id(s): {', '.join(map(str, subset['hotel_id'].tolist()))})."
    else:
        expl = "No hotel has occupancy rate exactly 68.5%."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No hotel in Dallas has a star level of 5."""
    subset = df[df["city"] == "Dallas"]
    condition = subset["star_level"] != 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Dallas hotels lack 5 stars."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Dallas hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel's cancellation rate is 14.7%, then it is located in Austin."""
    subset = df[df["cancellation_rate"] == 14.7]
    condition = subset["city"] == "Austin"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with 14.7% cancellation are in Austin."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, city: {', '.join(map(str, viol['city'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The majority of hotels have a star level of 5."""
    total = len(df)
    count = (df["star_level"] == 5).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} hotels ({count/total:.1%}) have 5 stars."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel is in Miami, then its average nightly rate is below 180."""
    subset = df[df["city"] == "Miami"]
    condition = subset["avg_nightly_rate"] < 180
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Miami hotels have avg nightly rate <180."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Miami hotel(s) violate (hotel_id(s): {', '.join(map(str, viol['hotel_id'].tolist()))}, rate: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_25.csv")
    # Convert columns that should be numeric
    numeric_cols = ["occupancy_rate", "avg_nightly_rate", "bookings_month",
                    "cancellation_rate", "staff_count", "star_level"]
    for col in numeric_cols:
        if col in df.columns:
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
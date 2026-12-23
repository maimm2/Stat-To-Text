import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have an occupancy rate of at least 67.2%."""
    subset = df[df["star_level"] == 5]
    condition = subset["occupancy_rate"] >= 67.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5‑star hotels meet the occupancy threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5‑star hotels violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists a hotel in Miami with a cancellation rate above 14%."""
    subset = df[df["city"] == "Miami"]
    truth = (subset["cancellation_rate"] > 14).any()
    if truth:
        expl = f"At least one Miami hotel has cancellation_rate >14%."
    else:
        expl = "No Miami hotel exceeds 14% cancellation."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels have a cancellation rate of 13% or higher."""
    condition = df["cancellation_rate"] >= 13
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels meet the condition."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No hotel in Denver has bookings exceeding 900 in a month."""
    subset = df[df["city"] == "Denver"]
    truth = (subset["bookings_month"] > 900).any() == False
    if truth:
        expl = "No Denver hotel exceeds 900 bookings."
    else:
        viol = subset[subset["bookings_month"] > 900]
        expl = f"{len(viol)} Denver hotel(s) exceed 900 bookings (values: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel has a staff count of 46, then its star level is 5."""
    subset = df[df["staff_count"] == 46]
    if subset.empty:
        truth = True
        expl = "No hotel has staff_count 46, so condition holds vacuously."
    else:
        condition = subset["star_level"] == 5
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with 46 staff are 5‑star."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotel(s) with 46 staff are not 5‑star (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in Seattle and has a star level of 3, then its average nightly rate is below $115."""
    subset = df[(df["city"] == "Seattle") & (df["star_level"] == 3)]
    if subset.empty:
        truth = True
        expl = "No Seattle hotel with 3 stars, condition holds vacuously."
    else:
        condition = subset["avg_nightly_rate"] < 115
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} matching hotels have avg_nightly_rate < $115."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotel(s) violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel with more than 900 bookings in a month."""
    truth = (df["bookings_month"] > 900).any()
    expl = "At least one hotel exceeds 900 bookings." if truth else "No hotel exceeds 900 bookings."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hotels in Dallas have a star level of 4."""
    subset = df[df["city"] == "Dallas"]
    if subset.empty:
        truth = True
        expl = "No Dallas hotels in data, condition holds vacuously."
    else:
        condition = subset["star_level"] == 4
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Dallas hotels are 4‑star."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Dallas hotel(s) are not 4‑star (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most hotels with a staff count of 30 or more have an occupancy rate above 80%."""
    subset = df[df["staff_count"] >= 30]
    if subset.empty:
        truth = True
        expl = "No hotels with staff >=30, condition holds vacuously."
    else:
        condition = subset["occupancy_rate"] > 80
        proportion = condition.mean()
        truth = proportion > 0.5
        expl = f"{proportion:.1%} of qualifying hotels meet the occupancy condition."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There is a hotel in Boston with a cancellation rate exceeding 15%."""
    subset = df[df["city"] == "Boston"]
    truth = (subset["cancellation_rate"] > 15).any()
    expl = "At least one Boston hotel exceeds 15% cancellation." if truth else "No Boston hotel exceeds 15% cancellation."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels with an average nightly rate above $220 have a star level of 5."""
    subset = df[df["avg_nightly_rate"] > 220]
    if subset.empty:
        truth = True
        expl = "No hotel has avg_nightly_rate > $220, condition holds vacuously."
    else:
        condition = subset["star_level"] == 5
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} high‑rate hotels are 5‑star."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotel(s) with rate >$220 are not 5‑star (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a hotel's cancellation rate is below 9%, then its staff count is 25 or fewer."""
    subset = df[df["cancellation_rate"] < 9]
    if subset.empty:
        truth = True
        expl = "No hotel has cancellation_rate < 9%, condition holds vacuously."
    else:
        condition = subset["staff_count"] <= 25
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} low‑cancellation hotels have staff <=25."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotel(s) violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists a hotel in Atlanta with a 5-star rating."""
    subset = df[(df["city"] == "Atlanta") & (df["star_level"] == 5)]
    truth = not subset.empty
    expl = "At least one Atlanta hotel is 5‑star." if truth else "No Atlanta hotel is 5‑star."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels in Seattle have a cancellation rate of at least 13%."""
    subset = df[df["city"] == "Seattle"]
    if subset.empty:
        truth = True
        expl = "No Seattle hotels in data, condition holds vacuously."
    else:
        condition = subset["cancellation_rate"] >= 13
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Seattle hotels meet the cancellation threshold."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Seattle hotel(s) violate (rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No hotel has both an occupancy rate above 90% and a cancellation rate below 5%."""
    condition = (df["occupancy_rate"] > 90) & (df["cancellation_rate"] < 5)
    truth = not condition.any()
    if truth:
        expl = "No hotel satisfies both conditions."
    else:
        viol = df[condition]
        expl = f"{len(viol)} hotel(s) violate (occupancy, cancellation): {list(zip(viol['occupancy_rate'], viol['cancellation_rate']))}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most hotels have a star level of 4 or higher."""
    condition = df["star_level"] >= 4
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels have star_level >=4."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There is at least one hotel where the average nightly rate is below $120 and the cancellation rate is below 10%."""
    condition = (df["avg_nightly_rate"] < 120) & (df["cancellation_rate"] < 10)
    truth = condition.any()
    if truth:
        expl = "At least one hotel satisfies both low rate and low cancellation."
    else:
        expl = "No hotel satisfies both criteria."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is located in Portland, then its occupancy rate is below 90%."""
    subset = df[df["city"] == "Portland"]
    if subset.empty:
        truth = True
        expl = "No Portland hotels in data, condition holds vacuously."
    else:
        condition = subset["occupancy_rate"] < 90
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Portland hotels have occupancy <90%."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Portland hotel(s) violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels with a star level of 3 have an average nightly rate below $150."""
    subset = df[df["star_level"] == 3]
    if subset.empty:
        truth = True
        expl = "No 3‑star hotels in data, condition holds vacuously."
    else:
        condition = subset["avg_nightly_rate"] < 150
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} 3‑star hotels have avg_nightly_rate < $150."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} 3‑star hotel(s) violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists a hotel with exactly 45 staff members."""
    truth = (df["staff_count"] == 45).any()
    expl = "At least one hotel has 45 staff members." if truth else "No hotel has exactly 45 staff members."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_15.csv")
    # Convert numeric columns safely
    numeric_cols = ["occupancy_rate", "avg_nightly_rate", "bookings_month",
                    "cancellation_rate", "staff_count", "star_level"]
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
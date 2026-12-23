import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have occupancy rates of at least 69.5%."""
    subset = df[df["star_level"] == 5]
    condition = subset["occupancy_rate"] >= 69.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels meet the occupancy threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotels violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No 3-star hotel has an average nightly rate below $120."""
    subset = df[df["star_level"] == 3]
    condition = subset["avg_nightly_rate"] >= 120
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 3-star hotels have avg nightly rate >= $120."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3-star hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels (14 out of 15) have an average nightly rate above $120."""
    total = len(df)
    count_above = (df["avg_nightly_rate"] > 120).sum()
    truth = count_above >= 14  # as per the phrasing
    expl = f"{count_above} out of {total} hotels have avg nightly rate > $120."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one hotel in Phoenix with an occupancy rate above 86%."""
    condition = (df["city"] == "Phoenix") & (df["occupancy_rate"] > 86)
    truth = condition.any()
    if truth:
        expl = "At least one Phoenix hotel satisfies the occupancy condition."
    else:
        expl = "No Phoenix hotel has occupancy > 86%."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one hotel in Denver with a cancellation rate below 10%."""
    condition = (df["city"] == "Denver") & (df["cancellation_rate"] < 10)
    truth = condition.any()
    if truth:
        expl = "At least one Denver hotel has cancellation rate < 10%."
    else:
        expl = "No Denver hotel meets the cancellation condition."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is located in Chicago, its average nightly rate is at least $125."""
    subset = df[df["city"] == "Chicago"]
    condition = subset["avg_nightly_rate"] >= 125
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Chicago hotels have avg nightly rate >= $125."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Chicago hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with a cancellation rate of 9.8% are located in Phoenix."""
    subset = df[df["cancellation_rate"] == 9.8]
    condition = subset["city"] == "Phoenix"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with 9.8% cancellation are in Phoenix."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} such hotels are not in Phoenix (cities: {', '.join(viol['city'].unique())})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No hotel in Atlanta has a staff count below 23."""
    subset = df[df["city"] == "Atlanta"]
    condition = subset["staff_count"] >= 23
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Atlanta hotels have staff count >= 23."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Atlanta hotels violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most hotels have monthly bookings exceeding 750."""
    total = len(df)
    count = (df["bookings_month"] > 750).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} hotels have bookings > 750."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a hotel's star level is 5, its average nightly rate is at least $122.2."""
    subset = df[df["star_level"] == 5]
    condition = subset["avg_nightly_rate"] >= 122.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels have avg nightly rate >= $122.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels in Boston have a star level of 4."""
    subset = df[df["city"] == "Boston"]
    condition = subset["star_level"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Boston hotels are 4-star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Boston hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in Austin has a staff count above 40."""
    subset = df[df["city"] == "Austin"]
    condition = subset["staff_count"] <= 40
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Austin hotels have staff count <= 40."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Austin hotels violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a hotel has an occupancy rate above 85%, it is a 5-star hotel."""
    subset = df[df["occupancy_rate"] > 85]
    condition = subset["star_level"] == 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with occupancy >85% are 5-star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one hotel with a staff count of exactly 46."""
    truth = (df["staff_count"] == 46).any()
    expl = "At least one hotel has staff count 46." if truth else "No hotel has staff count 46."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All 4-star hotels have cancellation rates between 9.5% and 13.7% inclusive."""
    subset = df[df["star_level"] == 4]
    condition = subset["cancellation_rate"].between(9.5, 13.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 4-star hotels have cancellation rates within [9.5,13.7]."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 4-star hotels violate (rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No hotel in Portland has a star level above 3."""
    subset = df[df["city"] == "Portland"]
    condition = subset["star_level"] <= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Portland hotels have star level <= 3."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Portland hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels have staff counts of 35 or more."""
    total = len(df)
    count = (df["staff_count"] >= 35).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} hotels have staff count >= 35."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is in Denver, its bookings_month exceed 850."""
    subset = df[df["city"] == "Denver"]
    condition = subset["bookings_month"] > 850
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Denver hotels have bookings_month > 850."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Denver hotels violate (bookings_month: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The hotel with the highest occupancy rate is a 5-star hotel in Phoenix."""
    max_occ = df["occupancy_rate"].max()
    top = df[df["occupancy_rate"] == max_occ]
    condition = (top["star_level"] == 5) & (top["city"] == "Phoenix")
    truth = condition.all()
    if truth:
        expl = f"The highest occupancy ({max_occ}%) belongs to {len(top)} hotel(s) that are 5-star in Phoenix."
    else:
        expl = f"The highest occupancy ({max_occ}%) hotel(s) do not all satisfy being 5-star in Phoenix (details: {top[['city','star_level']].to_dict(orient='records')})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The hotel with the lowest average nightly rate is a 4-star hotel in Phoenix."""
    min_rate = df["avg_nightly_rate"].min()
    bottom = df[df["avg_nightly_rate"] == min_rate]
    condition = (bottom["star_level"] == 4) & (bottom["city"] == "Phoenix")
    truth = condition.all()
    if truth:
        expl = f"The lowest avg nightly rate (${min_rate}) belongs to {len(bottom)} hotel(s) that are 4-star in Phoenix."
    else:
        expl = f"The lowest avg nightly rate (${min_rate}) hotel(s) do not all satisfy being 4-star in Phoenix (details: {bottom[['city','star_level']].to_dict(orient='records')})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_5.csv")
    # Convert columns to numeric where possible
    for col in ["occupancy_rate", "avg_nightly_rate", "bookings_month", "cancellation_rate", "staff_count", "star_level"]:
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
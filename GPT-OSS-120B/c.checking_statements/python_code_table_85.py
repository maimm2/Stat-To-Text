import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have an occupancy rate greater than 70%."""
    subset = df[df["star_level"] == 5]
    condition = subset["occupancy_rate"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels satisfy occupancy_rate > 70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotels violate (occupancy_rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All 3-star hotels have a cancellation rate greater than 8%."""
    subset = df[df["star_level"] == 3]
    condition = subset["cancellation_rate"] > 8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 3-star hotels satisfy cancellation_rate > 8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3-star hotels violate (cancellation_rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one hotel in Miami with an average nightly rate below 160."""
    subset = df[(df["city"] == "Miami") & (df["avg_nightly_rate"] < 160)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) in Miami with avg_nightly_rate < 160."
    else:
        expl = "No Miami hotel has avg_nightly_rate < 160."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists a hotel in Phoenix with an occupancy rate of exactly 88.4%."""
    subset = df[(df["city"] == "Phoenix") & (df["occupancy_rate"] == 88.4)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} Phoenix hotel(s) with occupancy_rate == 88.4."
    else:
        expl = "No Phoenix hotel has occupancy_rate exactly 88.4."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most hotels have an average nightly rate above 150."""
    total = len(df)
    count_above = (df["avg_nightly_rate"] > 150).sum()
    truth = count_above > total / 2
    expl = f"{count_above} of {total} hotels ({count_above/total:.1%}) have avg_nightly_rate > 150."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No 5-star hotel has a cancellation rate below 9%."""
    subset = df[df["star_level"] == 5]
    condition = subset["cancellation_rate"] >= 9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels have cancellation_rate >= 9."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotels violate (cancellation_rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a hotel is located in Phoenix, then its occupancy rate is at least 71.6%."""
    subset = df[df["city"] == "Phoenix"]
    condition = subset["occupancy_rate"] >= 71.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Phoenix hotels satisfy occupancy_rate >= 71.6."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Phoenix hotels violate (occupancy_rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a hotel is in Atlanta, then its cancellation rate is below 15%."""
    subset = df[df["city"] == "Atlanta"]
    condition = subset["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Atlanta hotels have cancellation_rate < 15."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Atlanta hotels violate (cancellation_rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The hotel with the highest bookings_month is located in Phoenix."""
    max_bookings = df["bookings_month"].max()
    top_hotels = df[df["bookings_month"] == max_bookings]
    truth = (top_hotels["city"] == "Phoenix").all()
    if truth:
        expl = f"The highest bookings_month ({max_bookings}) belongs to {len(top_hotels)} hotel(s) in Phoenix."
    else:
        cities = ', '.join(top_hotels["city"].unique())
        expl = f"The highest bookings_month ({max_bookings}) belongs to hotel(s) in other city(ies): {cities}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The hotel with the lowest average nightly rate is in Atlanta."""
    min_rate = df["avg_nightly_rate"].min()
    low_hotels = df[df["avg_nightly_rate"] == min_rate]
    truth = (low_hotels["city"] == "Atlanta").all()
    if truth:
        expl = f"The lowest avg_nightly_rate ({min_rate}) belongs to {len(low_hotels)} hotel(s) in Atlanta."
    else:
        cities = ', '.join(low_hotels["city"].unique())
        expl = f"The lowest avg_nightly_rate ({min_rate}) belongs to hotel(s) in other city(ies): {cities}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Among hotels with staff count of 40 or more, the average occupancy rate exceeds 70%."""
    subset = df[df["staff_count"] >= 40]
    if subset.empty:
        truth = False
        expl = "No hotels have staff_count >= 40."
    else:
        avg_occ = subset["occupancy_rate"].mean()
        truth = avg_occ > 70
        expl = f"{len(subset)} hotels meet staff_count >= 40; average occupancy_rate = {avg_occ:.2f}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Hotels in Boston have a star level of 5."""
    subset = df[df["city"] == "Boston"]
    if subset.empty:
        truth = False
        expl = "No hotels found in Boston."
    else:
        condition = subset["star_level"] == 5
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Boston hotels have star_level 5."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Boston hotels violate (star_levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The average cancellation rate across all 3-star hotels is above 12%."""
    subset = df[df["star_level"] == 3]
    if subset.empty:
        truth = False
        expl = "No 3-star hotels in dataset."
    else:
        avg_cancel = subset["cancellation_rate"].mean()
        truth = avg_cancel > 12
        expl = f"Average cancellation_rate for 3-star hotels = {avg_cancel:.2f}%."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No hotel has an occupancy rate above 90%."""
    condition = df["occupancy_rate"] <= 90
    truth = condition.all()
    if truth:
        expl = "All hotels have occupancy_rate <= 90."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} hotel(s) exceed 90% (occupancy_rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels with staff count of 45 or more have a star level of 4."""
    subset = df[df["staff_count"] >= 45]
    if subset.empty:
        truth = False
        expl = "No hotels have staff_count >= 45."
    else:
        condition = subset["star_level"] == 4
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with staff_count >= 45 have star_level 4."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotels violate (star_levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Phoenix has the most hotels in the dataset."""
    city_counts = df["city"].value_counts()
    max_count = city_counts.max()
    phoenix_count = city_counts.get("Phoenix", 0)
    truth = phoenix_count == max_count and (city_counts == max_count).sum() == 1
    if truth:
        expl = f"Phoenix leads with {phoenix_count} hotels."
    else:
        leaders = city_counts[city_counts == max_count].index.tolist()
        expl = f"Phoenix has {phoenix_count} hotels; leaders are {', '.join(leaders)} with {max_count} each."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The average nightly rate of 3-star hotels is above 180."""
    subset = df[df["star_level"] == 3]
    if subset.empty:
        truth = False
        expl = "No 3-star hotels in dataset."
    else:
        avg_rate = subset["avg_nightly_rate"].mean()
        truth = avg_rate > 180
        expl = f"Average nightly rate for 3-star hotels = {avg_rate:.2f}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Hotels with star level 4 have an average occupancy rate above 70%."""
    subset = df[df["star_level"] == 4]
    if subset.empty:
        truth = False
        expl = "No 4-star hotels in dataset."
    else:
        avg_occ = subset["occupancy_rate"].mean()
        truth = avg_occ > 70
        expl = f"Average occupancy_rate for 4-star hotels = {avg_occ:.2f}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The hotel with the lowest cancellation rate is in Atlanta."""
    min_cancel = df["cancellation_rate"].min()
    low_hotels = df[df["cancellation_rate"] == min_cancel]
    truth = (low_hotels["city"] == "Atlanta").all()
    if truth:
        expl = f"The lowest cancellation_rate ({min_cancel}) belongs to {len(low_hotels)} hotel(s) in Atlanta."
    else:
        cities = ', '.join(low_hotels["city"].unique())
        expl = f"The lowest cancellation_rate ({min_cancel}) belongs to hotel(s) in other city(ies): {cities}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with an average nightly rate above 220 have a star level of 3 or 5."""
    subset = df[df["avg_nightly_rate"] > 220]
    if subset.empty:
        truth = False
        expl = "No hotels have avg_nightly_rate > 220."
    else:
        condition = subset["star_level"].isin([3, 5])
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with avg_nightly_rate > 220 have star_level 3 or 5."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} hotel(s) violate (star_levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_85.csv")
    # Convert numeric columns safely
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
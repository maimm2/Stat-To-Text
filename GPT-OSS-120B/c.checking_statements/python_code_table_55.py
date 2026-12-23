import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in Austin have a star level of at least 3."""
    austin = df[df["city"] == "Austin"]
    condition = austin["star_level"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(austin)} Austin hotels have star level ≥ 3."
    else:
        viol = austin[~condition]
        expl = f"{len(viol)} Austin hotel(s) violate (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No hotel in Seattle has a cancellation rate above 13%."""
    seattle = df[df["city"] == "Seattle"]
    condition = seattle["cancellation_rate"] <= 13
    truth = condition.all()
    if truth:
        expl = f"No Seattle hotel exceeds 13% cancellation."
    else:
        viol = seattle[~condition]
        expl = f"{len(viol)} Seattle hotel(s) exceed 13% (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The hotel with the highest occupancy rate is the Boston property (HT055006) with 86.7%."""
    max_occ = df["occupancy_rate"].max()
    max_row = df[df["occupancy_rate"] == max_occ].iloc[0]
    truth = (max_row["hotel_id"] == "HT055006") and abs(max_occ - 86.7) < 1e-3
    if truth:
        expl = f"Hotel {max_row['hotel_id']} has the highest occupancy ({max_occ}%)."
    else:
        expl = f"Highest occupancy is {max_occ}% at hotel {max_row['hotel_id']}, not HT055006."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels have an average nightly rate exceeding $150."""
    condition = df["avg_nightly_rate"] > 150
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels exceed $150."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All 5‑star hotels have an average nightly rate greater than $130."""
    five_star = df[df["star_level"] == 5]
    condition = five_star["avg_nightly_rate"] > 130
    truth = condition.all()
    if truth:
        expl = f"All {len(five_star)} 5‑star hotels exceed $130."
    else:
        viol = five_star[~condition]
        expl = f"{len(viol)} 5‑star hotel(s) at $ {', '.join(map(str, viol['avg_nightly_rate']))}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one Dallas hotel with a staff count below 30."""
    dallas = df[df["city"] == "Dallas"]
    truth = (dallas["staff_count"] < 30).any()
    if truth:
        expl = f"At least one Dallas hotel has staff < 30."
    else:
        expl = f"No Dallas hotel has staff count below 30."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a hotel’s cancellation rate is 15% or higher, its occupancy rate is at least 70%."""
    subset = df[df["cancellation_rate"] >= 15]
    condition = subset["occupancy_rate"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels meeting the cancellation threshold also have occupancy ≥ 70%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No hotel in Miami has a star level of 4."""
    miami = df[df["city"] == "Miami"]
    condition = miami["star_level"] != 4
    truth = condition.all()
    if truth:
        expl = f"No Miami hotel is 4‑star."
    else:
        viol = miami[~condition]
        expl = f"{len(viol)} Miami hotel(s) are 4‑star (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The average staff count for Austin hotels is greater than 35."""
    austin = df[df["city"] == "Austin"]
    avg_staff = austin["staff_count"].mean()
    truth = avg_staff > 35
    expl = f"Average staff count for Austin = {avg_staff:.2f}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels have a cancellation rate below 12%."""
    condition = df["cancellation_rate"] < 12
    truth = condition.mean() > 0.5
    expl = f"{condition.mean():.1%} of hotels are below 12%."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels with a staff count of 40 or more have a star level of at least 3."""
    subset = df[df["staff_count"] >= 40]
    condition = subset["star_level"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff ≥40 have star ≥3."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) violate (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The lowest average nightly rate in the table is $130.0 at the Boston hotel (HT055011)."""
    min_rate = df["avg_nightly_rate"].min()
    min_row = df[df["avg_nightly_rate"] == min_rate].iloc[0]
    truth = (abs(min_rate - 130.0) < 1e-3) and (min_row["hotel_id"] == "HT055011")
    if truth:
        expl = f"Lowest rate $130.0 belongs to HT055011."
    else:
        expl = f"Lowest rate is ${min_rate:.2f} at hotel {min_row['hotel_id']}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists a hotel with bookings above 850 and an occupancy rate above 80% (Boston HT055006)."""
    condition = (df["hotel_id"] == "HT055006") & (df["bookings_month"] > 850) & (df["occupancy_rate"] > 80)
    truth = condition.any()
    if truth:
        expl = f"Hotel HT055006 satisfies both conditions."
    else:
        expl = f"HT055006 does not meet the required thresholds."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a hotel is located in Dallas, its average nightly rate is at least $174.3."""
    dallas = df[df["city"] == "Dallas"]
    condition = dallas["avg_nightly_rate"] >= 174.3
    truth = condition.all()
    if truth:
        expl = f"All {len(dallas)} Dallas hotels meet the rate threshold."
    else:
        viol = dallas[~condition]
        expl = f"{len(viol)} Dallas hotel(s) violate (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All 3‑star hotels have an average nightly rate below $215."""
    three_star = df[df["star_level"] == 3]
    condition = three_star["avg_nightly_rate"] < 215
    truth = condition.all()
    if truth:
        expl = f"All {len(three_star)} 3‑star hotels are below $215."
    else:
        viol = three_star[~condition]
        expl = f"{len(viol)} 3‑star hotel(s) exceed $215 (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Austin has the highest total number of bookings across its hotels."""
    bookings_by_city = df.groupby("city")["bookings_month"].sum()
    top_city = bookings_by_city.idxmax()
    truth = top_city == "Austin"
    expl = f"City with most bookings: {top_city} ({bookings_by_city[top_city]})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels have a staff count between 30 and 45 inclusive."""
    condition = df["staff_count"].between(30, 45, inclusive="both")
    truth = condition.mean() > 0.5
    expl = f"{condition.mean():.1%} of hotels have staff 30‑45."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists a hotel with an average nightly rate above $220 (Austin HT055015)."""
    condition = (df["hotel_id"] == "HT055015") & (df["avg_nightly_rate"] > 220)
    truth = condition.any()
    if truth:
        expl = f"Hotel HT055015 exceeds $220."
    else:
        expl = f"Hotel HT055015 does not exceed $220."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a hotel is in Boston, its cancellation rate does not exceed 9.4%."""
    boston = df[df["city"] == "Boston"]
    condition = boston["cancellation_rate"] <= 9.4
    truth = condition.all()
    if truth:
        expl = f"All {len(boston)} Boston hotels ≤9.4% cancellation."
    else:
        viol = boston[~condition]
        expl = f"{len(viol)} Boston hotel(s) exceed 9.4% (ids: {', '.join(viol['hotel_id']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The hotel with the lowest cancellation rate is the Seattle property (HT055004) at 8.7%."""
    min_rate = df["cancellation_rate"].min()
    min_row = df[df["cancellation_rate"] == min_rate].iloc[0]
    truth = (abs(min_rate - 8.7) < 1e-3) and (min_row["hotel_id"] == "HT055004")
    if truth:
        expl = f"Lowest cancellation rate $8.7% belongs to HT055004."
    else:
        expl = f"Lowest rate is {min_rate}% at hotel {min_row['hotel_id']}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_55.csv")
    # Convert numeric columns (except identifiers)
    for col in ["occupancy_rate", "avg_nightly_rate", "bookings_month", "cancellation_rate", "staff_count", "star_level"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
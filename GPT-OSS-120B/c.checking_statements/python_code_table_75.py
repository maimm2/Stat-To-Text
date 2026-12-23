import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have an average nightly rate of at least $135.5."""
    five_star = df[df["star_level"] == 5]
    condition = five_star["avg_nightly_rate"] >= 135.5
    truth = condition.all()
    if truth:
        expl = f"All {len(five_star)} 5-star hotels have avg nightly rate ≥ 135.5."
    else:
        viol = five_star[~condition]
        expl = f"{len(viol)} 5-star hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No 3-star hotel has an average nightly rate exceeding $200."""
    three_star = df[df["star_level"] == 3]
    condition = three_star["avg_nightly_rate"] <= 200
    truth = condition.all()
    if truth:
        expl = f"All {len(three_star)} 3-star hotels have avg nightly rate ≤ 200."
    else:
        viol = three_star[~condition]
        expl = f"{len(viol)} 3-star hotels exceed 200 (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Among 5-star hotels, the Boston hotel (HT075012) has the highest occupancy rate of 82.7%."""
    five_star = df[df["star_level"] == 5]
    target = five_star[five_star["hotel_id"] == "HT075012"]
    if target.empty:
        return False, "Boston 5-star hotel HT075012 not found."
    max_occ = five_star["occupancy_rate"].max()
    truth = (target["occupancy_rate"].iloc[0] == max_occ) and (abs(target["occupancy_rate"].iloc[0] - 82.7) < 1e-6)
    if truth:
        expl = f"HT075012 occupancy {target['occupancy_rate'].iloc[0]}% is the maximum among 5-star hotels."
    else:
        expl = f"Maximum occupancy among 5-star hotels is {max_occ}%, but HT075012 has {target['occupancy_rate'].iloc[0]}%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels have a cancellation rate below 12%."""
    total = len(df)
    below = (df["cancellation_rate"] < 12).sum()
    truth = below > total / 2
    expl = f"{below} of {total} hotels ({below/total:.1%}) have cancellation <12%."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All hotels in Austin have a staff count of at least 28."""
    austin = df[df["city"] == "Austin"]
    condition = austin["staff_count"] >= 28
    truth = condition.all()
    if truth:
        expl = f"All {len(austin)} Austin hotels meet staff ≥28."
    else:
        viol = austin[~condition]
        expl = f"{len(viol)} Austin hotels violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. At least one Portland hotel has an occupancy rate above 70%."""
    portland = df[df["city"] == "Portland"]
    truth = (portland["occupancy_rate"] > 70).any()
    if truth:
        count = (portland["occupancy_rate"] > 70).sum()
        expl = f"{count} Portland hotel(s) have occupancy >70%."
    else:
        expl = "No Portland hotel exceeds 70% occupancy."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The Chicago 5-star hotel (HT075010) has a higher average nightly rate ($147.7) than the Chicago 4-star hotel (HT075011) which has $138.5."""
    h5 = df[df["hotel_id"] == "HT075010"]
    h4 = df[df["hotel_id"] == "HT075011"]
    if h5.empty or h4.empty:
        return False, "One or both target hotels not found."
    rate5 = h5["avg_nightly_rate"].iloc[0]
    rate4 = h4["avg_nightly_rate"].iloc[0]
    truth = (abs(rate5 - 147.7) < 1e-6) and (abs(rate4 - 138.5) < 1e-6) and (rate5 > rate4)
    if truth:
        expl = f"HT075010 rate {rate5} > HT075011 rate {rate4} as expected."
    else:
        expl = f"Rates found: HT075010={rate5}, HT075011={rate4}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hotels with an occupancy rate above 80% have a cancellation rate below 15%."""
    high_occ = df[df["occupancy_rate"] > 80]
    condition = high_occ["cancellation_rate"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(high_occ)} hotels with occupancy >80% have cancellation <15%."
    else:
        viol = high_occ[~condition]
        expl = f"{len(viol)} hotel(s) violate (cancellation rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The Miami hotel (HT075009) has the lowest number of bookings per month (641) among all hotels."""
    target = df[df["hotel_id"] == "HT075009"]
    if target.empty:
        return False, "Miami hotel HT075009 not found."
    min_bookings = df["bookings_month"].min()
    truth = (target["bookings_month"].iloc[0] == min_bookings) and (target["bookings_month"].iloc[0] == 641)
    if truth:
        expl = f"HT075009 bookings {target['bookings_month'].iloc[0]} is the minimum."
    else:
        expl = f"Minimum bookings is {min_bookings}, but HT075009 has {target['bookings_month'].iloc[0]}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The average nightly rate of Boston hotels is $187.7."""
    boston = df[df["city"] == "Boston"]
    if boston.empty:
        return False, "No Boston hotels found."
    avg_rate = boston["avg_nightly_rate"].mean()
    truth = abs(avg_rate - 187.7) < 1e-2
    expl = f"Calculated average = {avg_rate:.2f}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All 4-star hotels have an occupancy rate below 77%."""
    four_star = df[df["star_level"] == 4]
    condition = four_star["occupancy_rate"] < 77
    truth = condition.all()
    if truth:
        expl = f"All {len(four_star)} 4-star hotels have occupancy <77%."
    else:
        viol = four_star[~condition]
        expl = f"{len(viol)} 4-star hotels violate (occupancies: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels with a staff count of 30 have an occupancy rate above 65%."""
    staff_30 = df[df["staff_count"] == 30]
    condition = staff_30["occupancy_rate"] > 65
    truth = condition.all()
    if truth:
        expl = f"All {len(staff_30)} hotels with staff=30 have occupancy >65%."
    else:
        viol = staff_30[~condition]
        expl = f"{len(viol)} hotel(s) violate (occupancies: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The hotel with the highest average nightly rate is the Boston 5-star hotel (HT075012) at $216.4."""
    max_rate = df["avg_nightly_rate"].max()
    target = df[df["hotel_id"] == "HT075012"]
    if target.empty:
        return False, "Boston 5-star hotel HT075012 not found."
    truth = (abs(target["avg_nightly_rate"].iloc[0] - 216.4) < 1e-2) and (abs(max_rate - 216.4) < 1e-2)
    if truth:
        expl = f"HT075012 rate {target['avg_nightly_rate'].iloc[0]} matches the maximum {max_rate}."
    else:
        expl = f"Maximum rate is {max_rate}, but HT075012 rate is {target['avg_nightly_rate'].iloc[0]}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one hotel in Phoenix with a cancellation rate above 12%."""
    phoenix = df[df["city"] == "Phoenix"]
    truth = (phoenix["cancellation_rate"] > 12).any()
    if truth:
        count = (phoenix["cancellation_rate"] > 12).sum()
        expl = f"{count} Phoenix hotel(s) have cancellation >12%."
    else:
        expl = "No Phoenix hotel exceeds 12% cancellation."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most 5-star hotels have an occupancy rate above 70%."""
    five_star = df[df["star_level"] == 5]
    above = (five_star["occupancy_rate"] > 70).sum()
    truth = above > len(five_star) / 2
    expl = f"{above} of {len(five_star)} 5-star hotels have occupancy >70% ({above/len(five_star):.1%})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Both the Dallas and Miami hotels have a star level of 3."""
    dallas = df[df["city"] == "Dallas"]
    miami = df[df["city"] == "Miami"]
    if dallas.empty or miami.empty:
        return False, "Dallas or Miami hotel not found."
    truth = (dallas["star_level"].iloc[0] == 3) and (miami["star_level"].iloc[0] == 3)
    expl = f"Dallas star={dallas['star_level'].iloc[0]}, Miami star={miami['star_level'].iloc[0]}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No hotel in Austin has a cancellation rate below 10%."""
    austin = df[df["city"] == "Austin"]
    condition = austin["cancellation_rate"] >= 10
    truth = condition.all()
    if truth:
        expl = f"All {len(austin)} Austin hotels have cancellation ≥10%."
    else:
        viol = austin[~condition]
        expl = f"{len(viol)} Austin hotel(s) violate (cancellation rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel has a star level of 5, then its bookings per month are at least 640."""
    five_star = df[df["star_level"] == 5]
    condition = five_star["bookings_month"] >= 640
    truth = condition.all()
    if truth:
        expl = f"All {len(five_star)} 5-star hotels have bookings ≥640."
    else:
        viol = five_star[~condition]
        expl = f"{len(viol)} 5-star hotel(s) violate (bookings: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The combined staff count of Chicago hotels is 84."""
    chicago = df[df["city"] == "Chicago"]
    total_staff = chicago["staff_count"].sum()
    truth = total_staff == 84
    expl = f"Combined staff = {total_staff}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The average occupancy rate of Phoenix hotels is 71.55%."""
    phoenix = df[df["city"] == "Phoenix"]
    if phoenix.empty:
        return False, "No Phoenix hotels found."
    avg_occ = phoenix["occupancy_rate"].mean()
    truth = abs(avg_occ - 71.55) < 1e-2
    expl = f"Calculated average occupancy = {avg_occ:.2f}%."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_75.csv")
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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have an occupancy rate of at least 66.1%."""
    subset = df[df["star_level"] == 5]
    condition = subset["occupancy_rate"] >= 66.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5-star hotels meet the occupancy threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5-star hotels violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in Denver with an occupancy rate above 80%."""
    subset = df[(df["city"] == "Denver") & (df["occupancy_rate"] > 80)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} Denver hotel(s) with occupancy > 80%."
    else:
        expl = "No Denver hotel has occupancy > 80%."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels have an average nightly rate exceeding $130."""
    condition = df["avg_nightly_rate"] > 130
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels exceed $130 (threshold > 50%)."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No 3-star hotel has an occupancy rate below 66%."""
    subset = df[df["star_level"] == 3]
    condition = subset["occupancy_rate"] >= 66
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 3-star hotels have occupancy ≥ 66%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3-star hotels violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel is located in Austin, then its staff count is 42."""
    antecedent = df["city"] == "Austin"
    consequent = df["staff_count"] == 42
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} Austin hotels have staff count 42."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} Austin hotel(s) have different staff counts (counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If an average nightly rate exceeds $220, then the hotel’s star level is 3."""
    antecedent = df["avg_nightly_rate"] > 220
    consequent = df["star_level"] == 3
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} hotels with rate > $220 are 3-star."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} hotel(s) with rate > $220 are not 3-star (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a hotel’s bookings per month exceed 850, then its cancellation rate is at least 11%."""
    antecedent = df["bookings_month"] > 850
    consequent = df["cancellation_rate"] >= 11
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} high‑booking hotels meet the cancellation threshold."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} hotel(s) exceed 850 bookings but have cancellation < 11% (rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel with a staff count greater than 40 and a 5-star rating."""
    subset = df[(df["staff_count"] > 40) & (df["star_level"] == 5)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) meeting both criteria."
    else:
        expl = "No hotel has staff > 40 and 5-star rating."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most hotels have a cancellation rate below 13%."""
    condition = df["cancellation_rate"] < 13
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels have cancellation < 13% (needs > 50%)."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels in Portland have an occupancy rate of at least 69%."""
    subset = df[df["city"] == "Portland"]
    if subset.empty:
        truth = True
        expl = "No Portland hotels in data; condition vacuously true."
    else:
        condition = subset["occupancy_rate"] >= 69
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Portland hotels meet the occupancy threshold."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Portland hotel(s) violate (rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in Chicago with a cancellation rate above 14%."""
    subset = df[(df["city"] == "Chicago") & (df["cancellation_rate"] > 14)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} Chicago hotel(s) with cancellation > 14%."
    else:
        expl = "No Chicago hotel exceeds 14% cancellation."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one hotel with bookings per month below 660."""
    subset = df[df["bookings_month"] < 660]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) with bookings < 660."
    else:
        expl = "All hotels have bookings ≥ 660."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most hotels have an average nightly rate above $150."""
    condition = df["avg_nightly_rate"] > 150
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels exceed $150 (needs > 50%)."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No hotel in Boston has a star level of 3."""
    subset = df[df["city"] == "Boston"]
    if subset.empty:
        truth = True
        expl = "No Boston hotels in data; condition vacuously true."
    else:
        condition = subset["star_level"] != 3
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} Boston hotels are not 3-star."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} Boston hotel(s) are 3-star."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a hotel’s bookings per month are less than 700, then its occupancy rate is above 70%."""
    antecedent = df["bookings_month"] < 700
    consequent = df["occupancy_rate"] > 70
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} low‑booking hotels have occupancy > 70%."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} hotel(s) with bookings < 700 have occupancy ≤ 70% (rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one 4-star hotel with an average nightly rate below $115."""
    subset = df[(df["star_level"] == 4) & (df["avg_nightly_rate"] < 115)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} 4-star hotel(s) with rate < $115."
    else:
        expl = "No 4-star hotel has rate < $115."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels with a staff count of 42 have a star level of either 5 or 3."""
    subset = df[df["staff_count"] == 42]
    condition = subset["star_level"].isin([5, 3])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff 42 are 5- or 3-star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotel(s) with staff 42 have other star levels (levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is located in Denver, then its bookings per month are at least 705."""
    antecedent = df["city"] == "Denver"
    consequent = df["bookings_month"] >= 705
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} Denver hotels have bookings ≥ 705."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} Denver hotel(s) have bookings < 705 (values: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one hotel with an average nightly rate between $210 and $225."""
    subset = df[df["avg_nightly_rate"].between(210, 225, inclusive="both")]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) with rate in [$210, $225]."
    else:
        expl = "No hotel has rate between $210 and $225."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel's average nightly rate is below $120, then its star level is 4."""
    antecedent = df["avg_nightly_rate"] < 120
    consequent = df["star_level"] == 4
    truth = (~antecedent | consequent).all()
    if truth:
        expl = f"All {antecedent.sum()} low‑rate hotels are 4-star."
    else:
        viol = df[antecedent & ~consequent]
        expl = f"{len(viol)} hotel(s) with rate < $120 are not 4-star (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_35.csv")
    # Convert columns that should be numeric
    numeric_cols = ["occupancy_rate", "avg_nightly_rate", "bookings_month",
                    "cancellation_rate", "staff_count", "star_level"]
    for col in numeric_cols:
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
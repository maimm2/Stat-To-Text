import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in Denver have an average nightly rate greater than $175."""
    subset = df[df["city"] == "Denver"]
    condition = subset["avg_nightly_rate"] > 175
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Denver hotels satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Denver hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All 5‑star hotels have an average nightly rate above $170."""
    subset = df[df["star_level"] == 5]
    condition = subset["avg_nightly_rate"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5‑star hotels satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5‑star hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels have a cancellation rate below 12%."""
    condition = df["cancellation_rate"] < 12
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels ({condition.sum()}/{len(df)}) have cancellation <12%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one hotel in Phoenix with an occupancy rate above 80%."""
    subset = df[(df["city"] == "Phoenix") & (df["occupancy_rate"] > 80)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} Phoenix hotel(s) with occupancy >80%."
    else:
        expl = "No Phoenix hotel meets the occupancy >80% condition."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel is located in Atlanta, then its star level is at least 3."""
    subset = df[df["city"] == "Atlanta"]
    condition = subset["star_level"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Atlanta hotels have star level ≥3."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Atlanta hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No hotel in Boston has a star level of 4."""
    subset = df[df["city"] == "Boston"]
    condition = subset["star_level"] != 4
    truth = condition.all()
    if truth:
        expl = f"No Boston hotel has star level 4 (checked {len(subset)} hotels)."
    else:
        viol = subset[subset["star_level"] == 4]
        expl = f"{len(viol)} Boston hotel(s) have star level 4."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with a staff count greater than 40 have an occupancy rate above 67%."""
    subset = df[df["staff_count"] > 40]
    condition = subset["occupancy_rate"] > 67
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff >40 satisfy occupancy >67%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (occupancies: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most 4‑star hotels have an average nightly rate between $110 and $180."""
    subset = df[df["star_level"] == 4]
    condition = subset["avg_nightly_rate"].between(110, 180, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of 4‑star hotels ({condition.sum()}/{len(subset)}) fall in $110‑$180 range."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one hotel with an occupancy rate below 66%."""
    subset = df[df["occupancy_rate"] < 66]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) with occupancy <66%."
    else:
        expl = "No hotel has occupancy <66%."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels with an average nightly rate above $200 are 5‑star properties."""
    subset = df[df["avg_nightly_rate"] > 200]
    condition = subset["star_level"] == 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with rate >$200 are 5‑star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No hotel with a cancellation rate above 15% has a 3‑star rating."""
    subset = df[df["cancellation_rate"] > 15]
    condition = subset["star_level"] != 3
    truth = condition.all()
    if truth:
        expl = f"No hotel with cancellation >15% is 3‑star (checked {len(subset)} hotels)."
    else:
        viol = subset[subset["star_level"] == 3]
        expl = f"{len(viol)} hotel(s) violate (ids: {', '.join(map(str, viol['hotel_id'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a hotel has more than 950 bookings in a month, then its average nightly rate exceeds $170."""
    subset = df[df["bookings_month"] > 950]
    condition = subset["avg_nightly_rate"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with >950 bookings have rate >$170."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels in Chicago have a staff count less than 35."""
    subset = df[df["city"] == "Chicago"]
    condition = subset["staff_count"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Chicago hotels have staff <35."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Chicago hotels violate (staff counts: {', '.join(map(str, viol['staff_count'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels with an occupancy rate above 85% are located in Atlanta."""
    subset = df[df["occupancy_rate"] > 85]
    condition = subset["city"] == "Atlanta"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with occupancy >85% are in Atlanta."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (cities: {', '.join(viol['city'].tolist())})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one hotel with exactly 30 staff members."""
    subset = df[df["staff_count"] == 30]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) with exactly 30 staff."
    else:
        expl = "No hotel has exactly 30 staff members."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No 3‑star hotel has an average nightly rate above $190."""
    subset = df[df["star_level"] == 3]
    condition = subset["avg_nightly_rate"] <= 190
    truth = condition.all()
    if truth:
        expl = f"No 3‑star hotel exceeds $190 (checked {len(subset)} hotels)."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3‑star hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels in Phoenix have an occupancy rate greater than 75%."""
    subset = df[df["city"] == "Phoenix"]
    condition = subset["occupancy_rate"] > 75
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of Phoenix hotels ({condition.sum()}/{len(subset)}) have occupancy >75%."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is in Denver, then its cancellation rate is below 10%."""
    subset = df[df["city"] == "Denver"]
    condition = subset["cancellation_rate"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Denver hotels have cancellation <10%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Denver hotels violate (rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels with a staff count less than 35 are either 5‑star or 3‑star properties."""
    subset = df[df["staff_count"] < 35]
    condition = subset["star_level"].isin([5, 3])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff <35 are 5‑star or 3‑star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with a cancellation rate under 9% are located in Denver or Atlanta."""
    subset = df[df["cancellation_rate"] < 9]
    condition = subset["city"].isin(["Denver", "Atlanta"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑cancellation hotels are in Denver or Atlanta."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (cities: {', '.join(viol['city'].tolist())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_95.csv")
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
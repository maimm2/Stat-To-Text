import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels have an occupancy rate of at least 65.0%."""
    subset = df[df["star_level"] == 5]
    condition = subset["occupancy_rate"] >= 65.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 5‑star hotels meet the occupancy threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 5‑star hotels violate (occupancy rates: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No 3-star hotel has an average nightly rate above 200."""
    subset = df[df["star_level"] == 3]
    condition = subset["avg_nightly_rate"] <= 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 3‑star hotels have avg nightly rate ≤200."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3‑star hotels exceed 200 (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one hotel in Austin with a cancellation rate above 15%."""
    subset = df[(df["city"] == "Austin") & (df["cancellation_rate"] > 15)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} Austin hotel(s) with cancellation >15%."
    else:
        expl = "No Austin hotel has cancellation >15%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels have an occupancy rate above 70%."""
    condition = df["occupancy_rate"] > 70
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels exceed 70% occupancy."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel is located in Boston, its average nightly rate is below 140."""
    subset = df[df["city"] == "Boston"]
    condition = subset["avg_nightly_rate"] < 140
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Boston hotels have avg nightly rate <140."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Boston hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels in Dallas have a cancellation rate below 10%."""
    subset = df[df["city"] == "Dallas"]
    condition = subset["cancellation_rate"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Dallas hotels have cancellation <10%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Dallas hotels violate (rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No hotel in Chicago has a star level below 5."""
    subset = df[df["city"] == "Chicago"]
    condition = subset["star_level"] >= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Chicago hotels have star level ≥5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Chicago hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel with a staff count of exactly 23."""
    subset = df[df["staff_count"] == 23]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) with staff count = 23."
    else:
        expl = "No hotel has staff count exactly 23."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel's occupancy rate is above 85%, its average nightly rate exceeds 190."""
    subset = df[df["occupancy_rate"] > 85]
    condition = subset["avg_nightly_rate"] > 190
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with occupancy >85% have avg nightly rate >190."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels with a cancellation rate below 9% have an occupancy rate of at least 78%."""
    subset = df[df["cancellation_rate"] < 9]
    condition = subset["occupancy_rate"] >= 78
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑cancellation hotels meet occupancy ≥78%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (occupancies: {', '.join(map(str, viol['occupancy_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most hotels have an average nightly rate above 150."""
    condition = df["avg_nightly_rate"] > 150
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels have avg nightly rate >150."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in Phoenix has a star level of 5."""
    subset = df[df["city"] == "Phoenix"]
    condition = subset["star_level"] != 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Phoenix hotels are not 5‑star."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Phoenix hotels are 5‑star."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a hotel has a staff count of 40 or more, its average nightly rate exceeds 120."""
    subset = df[df["staff_count"] >= 40]
    condition = subset["avg_nightly_rate"] > 120
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hotels with staff ≥40 have avg nightly rate >120."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (rates: {', '.join(map(str, viol['avg_nightly_rate'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels in Seattle have bookings per month above 700."""
    subset = df[df["city"] == "Seattle"]
    condition = subset["bookings_month"] > 700
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Seattle hotels have bookings >700."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Seattle hotels violate (bookings: {', '.join(map(str, viol['bookings_month'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one hotel with both occupancy rate below 70% and star level 5."""
    subset = df[(df["occupancy_rate"] < 70) & (df["star_level"] == 5)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} hotel(s) meeting both conditions."
    else:
        expl = "No hotel satisfies both occupancy <70% and star level 5."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No 3-star hotel has a cancellation rate above 13%."""
    subset = df[df["star_level"] == 3]
    condition = subset["cancellation_rate"] <= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 3‑star hotels have cancellation ≤13%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 3‑star hotels violate (cancellation rates: {', '.join(map(str, viol['cancellation_rate'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels have bookings per month between 700 and 900."""
    condition = df["bookings_month"].between(700, 900, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of hotels have bookings between 700 and 900."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is in Austin, its star level is either 4 or 5."""
    subset = df[df["city"] == "Austin"]
    condition = subset["star_level"].isin([4, 5])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} Austin hotels have star level 4 or 5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} Austin hotels violate (star levels: {', '.join(map(str, viol['star_level'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a hotel has bookings per month above 850, it is located in Boston, Dallas, Seattle, or Austin."""
    allowed = {"Boston", "Dallas", "Seattle", "Austin"}
    subset = df[df["bookings_month"] > 850]
    condition = subset["city"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑booking hotels are in allowed cities."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (cities: {', '.join(viol['city'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with an average nightly rate below 130 are located in Austin, Boston, or Dallas."""
    allowed = {"Austin", "Boston", "Dallas"}
    subset = df[df["avg_nightly_rate"] < 130]
    condition = subset["city"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑rate hotels are in allowed cities."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hotels violate (cities: {', '.join(viol['city'].unique())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_45.csv")
    # Convert columns that can be numeric
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors="ignore")
        except Exception:
            pass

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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. Most hotels in the table have a star_level of 5."""
    total = len(df)
    count5 = df[df["star_level"] == 5].shape[0]
    proportion = count5 / total
    truth = proportion > 0.5
    expl = f"{count5} out of {total} hotels ({proportion:.2%}) have star_level 5."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All hotels located in Austin have an average nightly rate exceeding $180."""
    austin = df[df["city"] == "Austin"]
    if austin.empty:
        truth = True
        expl = "No hotels in Austin; statement vacuously true."
    else:
        condition = austin["avg_nightly_rate"] > 180
        truth = condition.all()
        if truth:
            expl = f"All {len(austin)} Austin hotels have avg_nightly_rate > $180."
        else:
            viol = austin[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} Austin hotels violate the rule (ids: {ids})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one hotel with a staff count of 46."""
    condition = df["staff_count"] == 46
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with staff_count 46 (ids: {ids})."
    else:
        expl = "No hotel has a staff count of 46."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No hotel has a staff count lower than 24."""
    min_staff = df["staff_count"].min()
    truth = min_staff >= 24
    if truth:
        expl = f"Minimum staff_count is {min_staff} (>= 24)."
    else:
        viol = df[df["staff_count"] < 24]
        ids = viol["hotel_id"].tolist()
        expl = f"Hotels with staff_count < 24 found (ids: {ids})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All hotels with a cancellation rate below 10% have an average nightly rate below $150."""
    subset = df[df["cancellation_rate"] < 10]
    if subset.empty:
        truth = True
        expl = "No hotels with cancellation_rate < 10%; statement vacuously true."
    else:
        condition = subset["avg_nightly_rate"] < 150
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with cancellation_rate < 10% have avg_nightly_rate < $150."
        else:
            viol = subset[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} hotels violate the rule (ids: {ids})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists a hotel with an occupancy rate of 68.5%."""
    condition = df["occupancy_rate"] == 68.5
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with occupancy_rate 68.5% (ids: {ids})."
    else:
        expl = "No hotel has occupancy_rate 68.5%."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No hotel has an occupancy rate lower than 68.5%."""
    min_occ = df["occupancy_rate"].min()
    truth = min_occ >= 68.5
    if truth:
        expl = f"Minimum occupancy_rate is {min_occ} (>= 68.5%)."
    else:
        viol = df[df["occupancy_rate"] < 68.5]
        ids = viol["hotel_id"].tolist()
        expl = f"Hotels with occupancy_rate < 68.5% found (ids: {ids})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists a hotel with an occupancy rate below 70%."""
    condition = df["occupancy_rate"] < 70
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with occupancy_rate < 70% (ids: {ids})."
    else:
        expl = "No hotel has occupancy_rate below 70%."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists a hotel in Miami with an average nightly rate under $150."""
    condition = (df["city"] == "Miami") & (df["avg_nightly_rate"] < 150)
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} Miami hotel(s) with avg_nightly_rate < $150 (ids: {ids})."
    else:
        expl = "No Miami hotel has avg_nightly_rate under $150."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists a hotel with bookings_month over 900 and avg_nightly_rate below $180."""
    condition = (df["bookings_month"] > 900) & (df["avg_nightly_rate"] < 180)
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with bookings_month > 900 and avg_nightly_rate < $180 (ids: {ids})."
    else:
        expl = "No hotel satisfies bookings_month > 900 and avg_nightly_rate < $180."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a hotel with bookings_month under 700 and staff_count below 30."""
    condition = (df["bookings_month"] < 700) & (df["staff_count"] < 30)
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with bookings_month < 700 and staff_count < 30 (ids: {ids})."
    else:
        expl = "No hotel satisfies bookings_month < 700 and staff_count < 30."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels with a star_level of 3 have a staff count of at least 24."""
    subset = df[df["star_level"] == 3]
    if subset.empty:
        truth = True
        expl = "No hotels with star_level 3; statement vacuously true."
    else:
        condition = subset["staff_count"] >= 24
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} star_level 3 hotels have staff_count >= 24."
        else:
            viol = subset[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} star_level 3 hotels violate the rule (ids: {ids})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists a hotel with a cancellation rate above 15%."""
    condition = df["cancellation_rate"] > 15
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with cancellation_rate > 15% (ids: {ids})."
    else:
        expl = "No hotel has cancellation_rate above 15%."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No hotel has a cancellation rate above 15.2%."""
    max_cancel = df["cancellation_rate"].max()
    truth = max_cancel <= 15.2
    if truth:
        expl = f"Maximum cancellation_rate is {max_cancel} (<= 15.2%)."
    else:
        viol = df[df["cancellation_rate"] > 15.2]
        ids = viol["hotel_id"].tolist()
        expl = f"Hotels with cancellation_rate > 15.2% found (ids: {ids})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels with an average nightly rate above $200 have a booking month count between 600 and 1000."""
    subset = df[df["avg_nightly_rate"] > 200]
    if subset.empty:
        truth = True
        expl = "No hotels with avg_nightly_rate > $200; statement vacuously true."
    else:
        condition = subset["bookings_month"].between(600, 1000, inclusive="both")
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with avg_nightly_rate > $200 have bookings_month between 600 and 1000."
        else:
            viol = subset[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} hotels violate the rule (ids: {ids})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists a hotel with an average nightly rate of $120."""
    condition = df["avg_nightly_rate"] == 120
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with avg_nightly_rate $120 (ids: {ids})."
    else:
        expl = "No hotel has avg_nightly_rate $120."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists a hotel with staff count above 40 and avg_nightly_rate below 180."""
    condition = (df["staff_count"] > 40) & (df["avg_nightly_rate"] < 180)
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with staff_count > 40 and avg_nightly_rate < $180 (ids: {ids})."
    else:
        expl = "No hotel satisfies staff_count > 40 and avg_nightly_rate < $180."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All hotels with a staff count below 35 have a cancellation rate above 8%."""
    subset = df[df["staff_count"] < 35]
    if subset.empty:
        truth = True
        expl = "No hotels with staff_count < 35; statement vacuously true."
    else:
        condition = subset["cancellation_rate"] > 8
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with staff_count < 35 have cancellation_rate > 8%."
        else:
            viol = subset[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} hotels violate the rule (ids: {ids})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists a hotel with a star_level of 4 and an occupancy rate below 80%."""
    condition = (df["star_level"] == 4) & (df["occupancy_rate"] < 80)
    truth = condition.any()
    if truth:
        ids = df.loc[condition, "hotel_id"].tolist()
        expl = f"Found {len(ids)} hotel(s) with star_level 4 and occupancy_rate < 80% (ids: {ids})."
    else:
        expl = "No hotel satisfies star_level 4 and occupancy_rate < 80%."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with a booking month count above 900 have a staff count of at least 34."""
    subset = df[df["bookings_month"] > 900]
    if subset.empty:
        truth = True
        expl = "No hotels with bookings_month > 900; statement vacuously true."
    else:
        condition = subset["staff_count"] >= 34
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} hotels with bookings_month > 900 have staff_count >= 34."
        else:
            viol = subset[~condition]
            ids = viol["hotel_id"].tolist()
            expl = f"{len(viol)} hotels violate the rule (ids: {ids})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_25.csv")

    # Convert numeric columns safely.
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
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
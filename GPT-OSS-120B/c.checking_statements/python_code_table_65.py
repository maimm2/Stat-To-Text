import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All 5-star hotels in the table have an occupancy rate above 80%."""
    five_star = df[df["star_level"] == 5]
    condition = five_star["occupancy_rate"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(five_star)} 5-star hotels have occupancy > 80%."
    else:
        viol = five_star[~condition]
        expl = f"{len(viol)} 5-star hotels violate (occupancy rates: {viol['occupancy_rate'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No 3-star hotel has an occupancy rate above 80%."""
    three_star = df[df["star_level"] == 3]
    condition = three_star["occupancy_rate"] > 80
    truth = not condition.any()
    if truth:
        expl = f"No 3-star hotel exceeds 80% occupancy."
    else:
        viol = three_star[condition]
        expl = f"{len(viol)} 3-star hotels exceed 80% (rates: {viol['occupancy_rate'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The hotel with the highest average nightly rate (224.5) is a 4-star hotel in Chicago."""
    max_rate = df["avg_nightly_rate"].max()
    df_max = df[df["avg_nightly_rate"] == max_rate]
    truth = (max_rate == 224.5) and (df_max["star_level"] == 4).all() and (df_max["city"] == "Chicago").all()
    if truth:
        expl = f"Max rate is 224.5 and all such hotels are 4-star in Chicago ({len(df_max)} record)."
    else:
        expl = f"Max rate = {max_rate}. Conditions met? star_level==4: {(df_max['star_level'] == 4).all()}, city=='Chicago': {(df_max['city'] == 'Chicago').all()}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one hotel in Denver with a staff count of 41."""
    exists = ((df["city"] == "Denver") & (df["staff_count"] == 41)).any()
    truth = bool(exists)
    expl = "Found at least one matching hotel." if truth else "No Denver hotel has staff count 41."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most hotels (more than half) have a cancellation rate of at least 12%."""
    prop = (df["cancellation_rate"] >= 12).mean()
    truth = prop > 0.5
    expl = f"{prop:.2%} of hotels have cancellation >=12%."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is located in Seattle, its average nightly rate is either 124.0 or 216.0."""
    seattle = df[df["city"] == "Seattle"]
    allowed = {124.0, 216.0}
    condition = seattle["avg_nightly_rate"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(seattle)} Seattle hotels have allowed rates."
    else:
        viol = seattle[~condition]
        expl = f"{len(viol)} Seattle hotels have disallowed rates: {viol['avg_nightly_rate'].tolist()}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with occupancy rate above 85% have a cancellation rate above 14%."""
    high_occ = df[df["occupancy_rate"] > 85]
    condition = high_occ["cancellation_rate"] > 14
    truth = condition.all()
    if truth:
        expl = f"All {len(high_occ)} hotels with occupancy >85% have cancellation >14%."
    else:
        viol = high_occ[~condition]
        expl = f"{len(viol)} violate (cancellation rates: {viol['cancellation_rate'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No hotel with a staff count of 22 has a star level of 5."""
    staff_22 = df[df["staff_count"] == 22]
    condition = staff_22["star_level"] == 5
    truth = not condition.any()
    if truth:
        expl = "No staff‑22 hotel is 5‑star."
    else:
        viol = staff_22[condition]
        expl = f"{len(viol)} staff‑22 hotels are 5‑star."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The average nightly rate of hotels in Austin exceeds 160.0."""
    austin = df[df["city"] == "Austin"]
    if austin.empty:
        truth = False
        expl = "No Austin hotels in data."
    else:
        avg_rate = austin["avg_nightly_rate"].mean()
        truth = avg_rate > 160.0
        expl = f"Average rate = {avg_rate:.2f}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels in Chicago have occupancy rates above 68%."""
    chicago = df[df["city"] == "Chicago"]
    condition = chicago["occupancy_rate"] > 68
    truth = condition.all()
    if truth:
        expl = f"All {len(chicago)} Chicago hotels satisfy the condition."
    else:
        viol = chicago[~condition]
        expl = f"{len(viol)} violate (rates: {viol['occupancy_rate'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel with bookings per month above 900 and a star level of 4."""
    exists = ((df["bookings_month"] > 900) & (df["star_level"] == 4)).any()
    truth = bool(exists)
    expl = "Found matching hotel." if truth else "No hotel meets both criteria."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The hotel with a staff count of 45 has a cancellation rate equal to the minimum cancellation rate in the dataset."""
    staff_45 = df[df["staff_count"] == 45]
    if staff_45.empty:
        truth = False
        expl = "No hotel with staff count 45."
    else:
        min_cancel = df["cancellation_rate"].min()
        equal = (staff_45["cancellation_rate"] == min_cancel).all()
        truth = equal
        expl = f"Staff‑45 cancellation = {staff_45['cancellation_rate'].iloc[0]}, dataset min = {min_cancel}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a hotel has a star level of 5, its occupancy rate is above 80%."""
    # Same logic as stmt_1
    return stmt_1(df)

def stmt_14(df: pd.DataFrame):
    """14. Most 4-star hotels have occupancy rates above 70%."""
    four_star = df[df["star_level"] == 4]
    if four_star.empty:
        truth = False
        expl = "No 4-star hotels in data."
    else:
        prop = (four_star["occupancy_rate"] > 70).mean()
        truth = prop > 0.5
        expl = f"{prop:.2%} of 4-star hotels have occupancy >70%."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No hotel in Boston has a star level of 3."""
    boston = df[df["city"] == "Boston"]
    condition = boston["star_level"] == 3
    truth = not condition.any()
    if truth:
        expl = "No Boston hotel is 3‑star."
    else:
        viol = boston[condition]
        expl = f"{len(viol)} Boston hotels are 3‑star."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The combined bookings per month of the two Portland hotels exceed 1450."""
    portland = df[df["city"] == "Portland"]
    total = portland["bookings_month"].sum()
    truth = total > 1450
    expl = f"Combined bookings = {total}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels with average nightly rate above 200 are 3-star or 4-star."""
    high_rate = df[df["avg_nightly_rate"] > 200]
    condition = high_rate["star_level"].isin({3, 4})
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rate)} high‑rate hotels are 3‑ or 4‑star."
    else:
        viol = high_rate[~condition]
        expl = f"{len(viol)} violate (star levels: {viol['star_level'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel’s cancellation rate is below 9%, its star level is either 3 or 4."""
    low_cancel = df[df["cancellation_rate"] < 9]
    condition = low_cancel["star_level"].isin({3, 4})
    truth = condition.all()
    if truth:
        expl = f"All {len(low_cancel)} low‑cancel hotels are 3‑ or 4‑star."
    else:
        viol = low_cancel[~condition]
        expl = f"{len(viol)} violate (star levels: {viol['star_level'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The hotel with the highest staff count (45) is located in Atlanta."""
    max_staff = df["staff_count"].max()
    df_max = df[df["staff_count"] == max_staff]
    truth = (max_staff == 45) and (df_max["city"] == "Atlanta").all()
    if truth:
        expl = f"Max staff = 45 and all such hotels are in Atlanta ({len(df_max)} record)."
    else:
        expl = f"Max staff = {max_staff}. Condition city=='Atlanta'? {(df_max['city'] == 'Atlanta').all()}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels in Denver have occupancy rates above 70%."""
    denver = df[df["city"] == "Denver"]
    condition = denver["occupancy_rate"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(denver)} Denver hotels satisfy the condition."
    else:
        viol = denver[~condition]
        expl = f"{len(viol)} violate (rates: {viol['occupancy_rate'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_65.csv")
    # Convert numeric columns safely
    numeric_cols = ["occupancy_rate", "avg_nightly_rate", "bookings_month",
                    "cancellation_rate", "staff_count", "star_level"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14),
        (15, stmt_15), (16, stmt_16), (17, stmt_17), (18, stmt_18),
        (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
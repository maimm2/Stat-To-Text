import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the table have a star level of 3 or higher."""
    needed = ["star_level"]
    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    truth = bool(local["star_level"].ge(3).all())
    if truth:
        expl = f"All hotels have a star level of 3 or higher."
    else:
        viol = local[local["star_level"] < 3]
        preview = viol[["hotel_id", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with a star level less than 3. Violating rows: {preview}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 9.8 or higher."""
    needed = ["cancellation_rate"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    truth = bool(local["cancellation_rate"].ge(9.8).any())
    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 9.8 or higher."
    else:
        viol = local[local["cancellation_rate"] < 9.8]
        preview = viol[["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"No hotels have a cancellation rate of 9.8 or higher. Violating rows: {preview}."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in the table, if the city is Phoenix, then the occupancy rate is 84.2 or higher."""
    needed = ["city", "occupancy_rate"]
    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    antecedent = local["city"].eq("Phoenix")
    consequent = local["occupancy_rate"].ge(84.2)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels in the table have an average nightly rate of $125 or higher."""
    needed = ["avg_nightly_rate"]
    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    truth = bool(local["avg_nightly_rate"].ge(125).mode().values[0])
    if truth:
        expl = f"Most hotels have an average nightly rate of $125 or higher."
    else:
        viol = local[local["avg_nightly_rate"] < 125]
        preview = viol[["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Most hotels have an average nightly rate less than $125. Violating rows: {preview}."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel has a star level of 5, then its staff count is 37 or higher."""
    needed = ["star_level", "staff_count"]
    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    antecedent = local["star_level"].eq(5)
    consequent = local["staff_count"].ge(37)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels in the table with a cancellation rate of 13.7 or higher have a star level of 4 or higher."""
    needed = ["cancellation_rate", "star_level"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = local["cancellation_rate"].ge(13.7)
    consequent = local["star_level"].ge(4)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in the table with a booking month of 643 or higher."""
    needed = ["bookings_month"]
    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    truth = bool(local["bookings_month"].ge(643).any())
    if truth:
        expl = f"There exists at least one hotel with a booking month of 643 or higher."
    else:
        viol = local[local["bookings_month"] < 643]
        preview = viol[["hotel_id", "bookings_month"]].to_dict(orient="records")
        expl = f"No hotels have a booking month of 643 or higher. Violating rows: {preview}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all hotels in the table, if the city is Atlanta, then the average nightly rate is $202 or higher."""
    needed = ["city", "avg_nightly_rate"]
    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    antecedent = local["city"].eq("Atlanta")
    consequent = local["avg_nightly_rate"].ge(202)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No hotels in the table have a cancellation rate of 8.0 or lower and a star level of 5."""
    needed = ["cancellation_rate", "star_level"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = (local["cancellation_rate"].le(8.0)) & (local["star_level"].eq(5))
    viol = local[antecedent]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a hotel has a staff count of 46 or higher, then its star level is 5."""
    needed = ["staff_count", "star_level"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = local["staff_count"].ge(46)
    consequent = local["star_level"].eq(5)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "staff_count", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All hotels in the table with a star level of 4 have a staff count of 35 or higher."""
    needed = ["star_level", "staff_count"]
    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    antecedent = local["star_level"].eq(4)
    consequent = local["staff_count"].ge(35)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one hotel in the table with an occupancy rate of 75.4 or lower."""
    needed = ["occupancy_rate"]
    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    truth = bool(local["occupancy_rate"].le(75.4).any())
    if truth:
        expl = f"There exists at least one hotel with an occupancy rate of 75.4 or lower."
    else:
        viol = local[local["occupancy_rate"] > 75.4]
        preview = viol[["hotel_id", "occupancy_rate"]].to_dict(orient="records")
        expl = f"No hotels have an occupancy rate of 75.4 or lower. Violating rows: {preview}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all hotels in the table, if the city is Denver, then the average nightly rate is $146.7 or higher."""
    needed = ["city", "avg_nightly_rate"]
    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    antecedent = local["city"].eq("Denver")
    consequent = local["avg_nightly_rate"].ge(146.7)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most hotels in the table have a cancellation rate of 9.5 or lower."""
    needed = ["cancellation_rate"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    truth = bool(local["cancellation_rate"].le(9.5).mode().values[0])
    if truth:
        expl = f"Most hotels have a cancellation rate of 9.5 or lower."
    else:
        viol = local[local["cancellation_rate"] > 9.5]
        preview = viol[["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Most hotels have a cancellation rate greater than 9.5. Violating rows: {preview}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a hotel has a cancellation rate of 14.0 or higher, then its star level is 5."""
    needed = ["cancellation_rate", "star_level"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = local["cancellation_rate"].ge(14.0)
    consequent = local["star_level"].eq(5)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All hotels in the table with a star level of 3 have a staff count of 32 or lower."""
    needed = ["star_level", "staff_count"]
    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    antecedent = local["star_level"].eq(3)
    consequent = local["staff_count"].le(32)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one hotel in the table with a booking month of 976 or higher."""
    needed = ["bookings_month"]
    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    truth = bool(local["bookings_month"].ge(976).any())
    if truth:
        expl = f"There exists at least one hotel with a booking month of 976 or higher."
    else:
        viol = local[local["bookings_month"] < 976]
        preview = viol[["hotel_id", "bookings_month"]].to_dict(orient="records")
        expl = f"No hotels have a booking month of 976 or higher. Violating rows: {preview}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all hotels in the table, if the city is Chicago, then the occupancy rate is 78.9 or higher."""
    needed = ["city", "occupancy_rate"]
    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    antecedent = local["city"].eq("Chicago")
    consequent = local["occupancy_rate"].ge(78.9)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No hotels in the table have a cancellation rate of 13.6 or higher and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = (local["cancellation_rate"].ge(13.6)) & (local["star_level"].eq(4))
    viol = local[antecedent]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel has a staff count of 38 or higher, then its star level is 4."""
    needed = ["staff_count", "star_level"]
    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    antecedent = local["staff_count"].ge(38)
    consequent = local["star_level"].eq(4)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "staff_count", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_5.csv")
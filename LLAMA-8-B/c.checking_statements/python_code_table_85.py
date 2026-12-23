import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the table have a star level of 3 or higher."""
    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].ge(3).all())

    if truth:
        expl = f"All hotels have a star level of 3 or higher."
    else:
        preview = local[local["star_level"] < 3][["hotel_id", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a star level less than 3. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 9.1%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(9.1).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 9.1%."
    else:
        expl = f"No hotels have a cancellation rate of 9.1%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in the table, if the city is Boston, then the occupancy rate is greater than 78%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Boston")
    consequent = local["occupancy_rate"].gt(78)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels in the table have an average nightly rate greater than $150."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    truth = bool(local["avg_nightly_rate"].gt(150).any())

    if truth:
        expl = f"Most hotels have an average nightly rate greater than $150."
    else:
        preview = local[local["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found hotels with an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotels in the table have a cancellation rate greater than 14.4%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].lt(14.4).all())

    if truth:
        expl = f"No hotels have a cancellation rate greater than 14.4%."
    else:
        preview = local[local["cancellation_rate"] > 14.4][["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate greater than 14.4%. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in Miami, then its average nightly rate is greater than $157."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Miami")
    consequent = local["avg_nightly_rate"].gt(157)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels in the table with a star level of 5 have an occupancy rate greater than 78.6%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["star_level"].eq(5)
    consequent = local["occupancy_rate"].gt(78.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with a staff count of 31."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].eq(31).any())

    if truth:
        expl = f"There exists at least one hotel with a staff count of 31."
    else:
        expl = f"No hotels have a staff count of 31."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in the table, if the city is Austin, then the star level is 4 or 5."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["city"].astype(str).str.strip().eq("Austin")
    consequent = local["star_level"].isin([4, 5])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels in the table have a cancellation rate greater than 8.8%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].gt(8.8).any())

    if truth:
        expl = f"Most hotels have a cancellation rate greater than 8.8%."
    else:
        preview = local[local["cancellation_rate"] <= 8.8][["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate less than or equal to 8.8%. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a hotel is in Phoenix, then its average nightly rate is between $136.1 and $182.9."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Phoenix")
    consequent = local["avg_nightly_rate"].between(136.1, 182.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels in the table with a cancellation rate of 9.1% have a city of Boston."""
    needed = ["cancellation_rate", "city"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    antecedent = local["cancellation_rate"].eq(9.1)
    consequent = local["city"].astype(str).str.strip().eq("Boston")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "city"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one hotel in the table with a bookings month of 694."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].eq(694).any())

    if truth:
        expl = f"There exists at least one hotel with a bookings month of 694."
    else:
        expl = f"No hotels have a bookings month of 694."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all hotels in the table, if the star level is 3, then the staff count is less than 41."""
    needed = ["star_level", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["star_level"].eq(3)
    consequent = local["staff_count"].lt(41)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most hotels in the table have a staff count greater than 30."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].gt(30).any())

    if truth:
        expl = f"Most hotels have a staff count greater than 30."
    else:
        preview = local[local["staff_count"] <= 30][["hotel_id", "staff_count"]].to_dict(orient="records")
        expl = f"Found hotels with a staff count less than or equal to 30. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a hotel is in Atlanta, then its average nightly rate is greater than $115.6."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Atlanta")
    consequent = local["avg_nightly_rate"].gt(115.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels in the table with a star level of 5 have a city of Boston or Austin."""
    needed = ["star_level", "city"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["star_level"].eq(5)
    consequent = local["city"].isin(["Boston", "Austin"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "city"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one hotel in the table with a cancellation rate of 14.6%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(14.6).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 14.6%."
    else:
        expl = f"No hotels have a cancellation rate of 14.6%."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all hotels in the table, if the city is Denver, then the occupancy rate is less than 64.5%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Denver")
    consequent = local["occupancy_rate"].lt(64.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most hotels in the table have a bookings month greater than 694."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].gt(694).any())

    if truth:
        expl = f"Most hotels have a bookings month greater than 694."
    else:
        preview = local[local["bookings_month"] <= 694][["hotel_id", "bookings_month"]].to_dict(orient="records")
        expl = f"Found hotels with a bookings month less than or equal to 694. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_85.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 13.3."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(13.3).any())

    if truth:
        expl = f"Found a hotel with a cancellation rate of 13.3."
    else:
        expl = f"No hotel found with a cancellation rate of 13.3."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels in the table have an occupancy rate greater than 70.0."""

    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    truth = bool(local["occupancy_rate"].gt(70.0).all())

    if truth:
        expl = f"Most hotels have an occupancy rate greater than 70.0."
    else:
        expl = f"Most hotels do not have an occupancy rate greater than 70.0."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No hotels have a cancellation rate greater than 15.2."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].lt(15.2).all())

    if truth:
        expl = f"No hotel has a cancellation rate greater than 15.2."
    else:
        expl = f"A hotel has a cancellation rate greater than 15.2."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a hotel is in Austin, then its average nightly rate is greater than $124.3."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])
    local["city"] = local["city"].astype(str).str.strip().str.lower()

    antecedent = local["city"].eq("austin")
    consequent = local["avg_nightly_rate"].gt(124.3)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels in Austin have a star level of 5."""

    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip().str.lower()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["city"].eq("austin")
    consequent = local["star_level"].eq(5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in the table with a staff count of 23."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].eq(23).any())

    if truth:
        expl = f"Found a hotel with a staff count of 23."
    else:
        expl = f"No hotel found with a staff count of 23."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most hotels in the table have a staff count greater than 30."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].gt(30).all())

    if truth:
        expl = f"Most hotels have a staff count greater than 30."
    else:
        expl = f"Most hotels do not have a staff count greater than 30."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel is in Boston, then its average nightly rate is less than $183.9."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])
    local["city"] = local["city"].astype(str).str.strip().str.lower()

    antecedent = local["city"].eq("boston")
    consequent = local["avg_nightly_rate"].lt(183.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels in Boston have a star level of 5."""

    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip().str.lower()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["city"].eq("boston")
    consequent = local["star_level"].eq(5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in the table with a bookings month of 672."""

    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].eq(672).any())

    if truth:
        expl = f"Found a hotel with a bookings month of 672."
    else:
        expl = f"No hotel found with a bookings month of 672."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most hotels in the table have a bookings month greater than 700."""

    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].gt(700).all())

    if truth:
        expl = f"Most hotels have a bookings month greater than 700."
    else:
        expl = f"Most hotels do not have a bookings month greater than 700."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a hotel has a star level of 5, then its occupancy rate is greater than 69.3."""

    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["star_level"].eq(5)
    consequent = local["occupancy_rate"].gt(69.3)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["star_level", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All hotels with a star level of 5 have a cancellation rate less than 15.1."""

    needed = ["star_level", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["star_level"].eq(5)
    consequent = local["cancellation_rate"].lt(15.1)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["star_level", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one hotel in the table with a cancellation rate of 8.2."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(8.2).any())

    if truth:
        expl = f"Found a hotel with a cancellation rate of 8.2."
    else:
        expl = f"No hotel found with a cancellation rate of 8.2."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most hotels in the table have a cancellation rate less than 13.3."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].lt(13.3).all())

    if truth:
        expl = f"Most hotels have a cancellation rate less than 13.3."
    else:
        expl = f"Most hotels do not have a cancellation rate less than 13.3."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a hotel is in Phoenix, then its average nightly rate is greater than $146.6."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])
    local["city"] = local["city"].astype(str).str.strip().str.lower()

    antecedent = local["city"].eq("phoenix")
    consequent = local["avg_nightly_rate"].gt(146.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All hotels in Phoenix have a star level of either 3 or 4."""

    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["city"] = local["city"].astype(str).str.strip().str.lower()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    antecedent = local["city"].eq("phoenix")
    consequent = local["star_level"].isin([3, 4])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one hotel in the table with a staff count of 40."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].eq(40).any())

    if truth:
        expl = f"Found a hotel with a staff count of 40."
    else:
        expl = f"No hotel found with a staff count of 40."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most hotels in the table have a staff count greater than 30."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].gt(30).all())

    if truth:
        expl = f"Most hotels have a staff count greater than 30."
    else:
        expl = f"Most hotels do not have a staff count greater than 30."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_45.csv")
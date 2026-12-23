import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels have a star level of either 3 or 4."""

    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].isin([3, 4]).all())

    if truth:
        expl = f"All hotels have a star level of either 3 or 4."
    else:
        preview = local[["star_level"]].to_dict(orient="records")
        expl = f"Found hotels with star level not in [3, 4]. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 14.5."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(14.5).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 14.5."
    else:
        expl = f"No hotel has a cancellation rate of 14.5."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in the table, if the city is seattle, then the staff count is less than 37."""

    needed = ["city", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["city"].astype(str).str.strip().eq("seattle")
    consequent = local["staff_count"] < 37

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels in the table have an occupancy rate greater than 65."""

    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    truth = bool(local["occupancy_rate"] > 65).all()

    if truth:
        expl = f"Most hotels have an occupancy rate greater than 65."
    else:
        preview = local[["occupancy_rate"]].to_dict(orient="records")
        expl = f"Most hotels do not have an occupancy rate greater than 65. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotels in the table have a cancellation rate greater than 14.9."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"] <= 14.9).all()

    if truth:
        expl = f"No hotels have a cancellation rate greater than 14.9."
    else:
        preview = local[["cancellation_rate"]].to_dict(orient="records")
        expl = f"Some hotels have a cancellation rate greater than 14.9. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in denver, then the average nightly rate is less than 164.7."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("denver")
    consequent = local["avg_nightly_rate"] < 164.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels in the table have a bookings month greater than 647."""

    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"] > 647).all()

    if truth:
        expl = f"All hotels have a bookings month greater than 647."
    else:
        preview = local[["bookings_month"]].to_dict(orientation="records")
        expl = f"Some hotels do not have a bookings month greater than 647. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with a staff count of 41."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].eq(41).any())

    if truth:
        expl = f"There exists at least one hotel with a staff count of 41."
    else:
        expl = f"No hotel has a staff count of 41."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in the table, if the city is atlanta, then the occupancy rate is greater than 70."""

    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("atlanta")
    consequent = local["occupancy_rate"] > 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "occupancy_rate"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels in the table have a star level of 3."""

    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].eq(3).all())

    if truth:
        expl = f"Most hotels have a star level of 3."
    else:
        preview = local[["star_level"]].to_dict(orientation="records")
        expl = f"Most hotels do not have a star level of 3. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a hotel is in austin, then the average nightly rate is greater than 163.1."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("austin")
    consequent = local["avg_nightly_rate"] > 163.1

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All hotels in the table have a cancellation rate greater than 8.3."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"] > 8.3).all()

    if truth:
        expl = f"All hotels have a cancellation rate greater than 8.3."
    else:
        preview = local[["cancellation_rate"]].to_dict(orientation="records")
        expl = f"Some hotels do not have a cancellation rate greater than 8.3. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one hotel in the table with an occupancy rate of 78.8."""

    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    truth = bool(local["occupancy_rate"].eq(78.8).any())

    if truth:
        expl = f"There exists at least one hotel with an occupancy rate of 78.8."
    else:
        expl = f"No hotel has an occupancy rate of 78.8."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all hotels in the table, if the city is miami, then the staff count is less than 25."""

    needed = ["city", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = local["city"].astype(str).str.strip().eq("miami")
    consequent = local["staff_count"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "staff_count"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most hotels in the table have a bookings month greater than 696."""

    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"] > 696).all()

    if truth:
        expl = f"Most hotels have a bookings month greater than 696."
    else:
        preview = local[["bookings_month"]].to_dict(orientation="records")
        expl = f"Most hotels do not have a bookings month greater than 696. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a hotel is in phoenix, then the cancellation rate is greater than 14.9."""

    needed = ["city", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("phoenix")
    consequent = local["cancellation_rate"] > 14.9

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "cancellation_rate"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels in the table have a star level of either 3 or 4."""

    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].isin([3, 4]).all())

    if truth:
        expl = f"All hotels have a star level of either 3 or 4."
    else:
        preview = local[["star_level"]].to_dict(orientation="records")
        expl = f"Some hotels do not have a star level of either 3 or 4. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one hotel in the table with a staff count of 36."""

    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].eq(36).any())

    if truth:
        expl = f"There exists at least one hotel with a staff count of 36."
    else:
        expl = f"No hotel has a staff count of 36."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all hotels in the table, if the city is chicago, then the average nightly rate is greater than 199.9."""

    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("chicago")
    consequent = local["avg_nightly_rate"] > 199.9

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["city", "avg_nightly_rate"]].to_dict(orientation="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most hotels in the table have a cancellation rate greater than 10.1."""

    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"] > 10.1).all()

    if truth:
        expl = f"Most hotels have a cancellation rate greater than 10.1."
    else:
        preview = local[["cancellation_rate"]].to_dict(orientation="records")
        expl = f"Most hotels do not have a cancellation rate greater than 10.1. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_65.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the dataset have an occupancy rate between 66.1% and 87.7%."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"].between(66.1, 87.7, inclusive="both"))
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in Denver with an occupancy rate greater than 85%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Denver")) & (local["occupancy_rate"] > 85)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Denver with occupancy rate greater than 85%."
    else:
        expl = f"No hotels in Denver have occupancy rate greater than 85%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels in the dataset have an average nightly rate greater than $150."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"] > 150)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have average nightly rate greater than $150."
    else:
        expl = f"Not most hotels have average nightly rate greater than $150."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a hotel has a star level of 5, then its average nightly rate is greater than $135."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 5)
    consequent = (local["avg_nightly_rate"] > 135)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotel in the dataset has a cancellation rate greater than 15.3% and a staff count less than 30."""
    needed = ["cancellation_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate", "staff_count"])

    mask = (local["cancellation_rate"] > 15.3) & (local["staff_count"] < 30)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have cancellation rate greater than 15.3% and staff count less than 30."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels in Chicago have a staff count greater than 22."""
    needed = ["city", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["city"].astype(str).str.strip().eq("Chicago")) & ~(local["staff_count"] > 22)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All hotels in Chicago have staff count greater than 22."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in Austin with an occupancy rate greater than 73%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Austin")) & (local["occupancy_rate"] > 73)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Austin with occupancy rate greater than 73%."
    else:
        expl = f"No hotels in Austin have occupancy rate greater than 73%."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most hotels in the dataset have a bookings month greater than 700."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    mask = (local["bookings_month"] > 700)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have bookings month greater than 700."
    else:
        expl = f"Not most hotels have bookings month greater than 700."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel has a star level of 3, then its occupancy rate is less than 80%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    antecedent = (local["star_level"] == 3)
    consequent = (local["occupancy_rate"] < 80)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels in the dataset with a staff count greater than 40 have an occupancy rate greater than 75%."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    mask = (local["staff_count"] > 40) & ~(local["occupancy_rate"] > 75)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All hotels with staff count greater than 40 have occupancy rate greater than 75%."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in Dallas with an average nightly rate greater than $200."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Dallas")) & (local["avg_nightly_rate"] > 200)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Dallas with average nightly rate greater than $200."
    else:
        expl = f"No hotels in Dallas have average nightly rate greater than $200."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in the dataset has a cancellation rate less than 8.6% and a staff count greater than 45."""
    needed = ["cancellation_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate", "staff_count"])

    mask = (local["cancellation_rate"] < 8.6) & (local["staff_count"] > 45)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have cancellation rate less than 8.6% and staff count greater than 45."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels in the dataset with a star level of 5 have an average nightly rate greater than $135."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    mask = (local["star_level"] == 5) & ~(local["avg_nightly_rate"] > 135)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All hotels with star level of 5 have average nightly rate greater than $135."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most hotels in the dataset have a cancellation rate less than 15%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["cancellation_rate"] < 15)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have cancellation rate less than 15%."
    else:
        expl = f"Not most hotels have cancellation rate less than 15%."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a hotel has an occupancy rate greater than 80%, then its bookings month is greater than 700."""
    needed = ["occupancy_rate", "bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "bookings_month"])

    antecedent = (local["occupancy_rate"] > 80)
    consequent = (local["bookings_month"] > 700)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one hotel in Portland with an occupancy rate less than 70%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Portland")) & (local["occupancy_rate"] < 70)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Portland with occupancy rate less than 70%."
    else:
        expl = f"No hotels in Portland have occupancy rate less than 70%."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels in the dataset with a staff count less than 30 have an occupancy rate less than 80%."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    mask = (local["staff_count"] < 30) & ~(local["occupancy_rate"] < 80)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All hotels with staff count less than 30 have occupancy rate less than 80%."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No hotel in the dataset has a star level of 4 and an occupancy rate greater than 80%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    mask = (local["star_level"] == 4) & (local["occupancy_rate"] > 80)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have star level of 4 and occupancy rate greater than 80%."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most hotels in the dataset have an average nightly rate less than $220."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"] < 220)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have average nightly rate less than $220."
    else:
        expl = f"Not most hotels have average nightly rate less than $220."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel has a bookings month greater than 900, then its occupancy rate is greater than 75%."""
    needed = ["bookings_month", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["bookings_month", "occupancy_rate"])

    antecedent = (local["bookings_month"] > 900)
    consequent = (local["occupancy_rate"] > 75)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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
    main("./GPT-3-Tables/table_35.csv")
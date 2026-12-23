import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the dataset have an occupancy rate between 64.1 and 85.3 percent."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"].between(64.1, 85.3, inclusive="both"))
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in Austin with an average nightly rate greater than $200."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Austin")) & (local["avg_nightly_rate"] > 200)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Austin with an average nightly rate greater than $200."
    else:
        expl = f"No hotels in Austin have an average nightly rate greater than $200."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels in the dataset have a cancellation rate less than 15 percent."""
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
        expl = f"Most hotels have a cancellation rate less than 15 percent."
    else:
        expl = f"Not most hotels have a cancellation rate less than 15 percent."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a hotel has a star level of 5, then its average nightly rate is greater than $150."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 5)
    consequent = (local["avg_nightly_rate"] > 150)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotel in the dataset has a staff count greater than 43."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["staff_count"] > 43)
    truth = bool(mask.empty)

    if truth:
        expl = f"No hotels have a staff count greater than 43."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with a staff count greater than 43. Hotels: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels in Phoenix have a star level of 3."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Phoenix")) & ~(local["star_level"] == 3)
    truth = bool(mask.empty)

    if truth:
        expl = f"All hotels in Phoenix have a star level of 3."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels in Phoenix with a star level not equal to 3. Hotels: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in Chicago with a star level of 4."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Chicago")) & (local["star_level"] == 4)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Chicago with a star level of 4."
    else:
        expl = f"No hotels in Chicago have a star level of 4."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most hotels in the dataset have an occupancy rate greater than 70 percent."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"] > 70)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have an occupancy rate greater than 70 percent."
    else:
        expl = f"Not most hotels have an occupancy rate greater than 70 percent."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel has an occupancy rate greater than 80 percent, then its staff count is greater than 30."""
    needed = ["occupancy_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "staff_count"])

    antecedent = (local["occupancy_rate"] > 80)
    consequent = (local["staff_count"] > 30)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels in Boston have an average nightly rate greater than $150."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Boston")) & ~(local["avg_nightly_rate"] > 150)
    truth = bool(mask.empty)

    if truth:
        expl = f"All hotels in Boston have an average nightly rate greater than $150."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels in Boston with an average nightly rate not greater than $150. Hotels: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in Austin with an occupancy rate less than 75 percent."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Austin")) & (local["occupancy_rate"] < 75)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Austin with an occupancy rate less than 75 percent."
    else:
        expl = f"No hotels in Austin have an occupancy rate less than 75 percent."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in the dataset has a cancellation rate greater than 16 percent."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["cancellation_rate"] > 16)
    truth = bool(mask.empty)

    if truth:
        expl = f"No hotels have a cancellation rate greater than 16 percent."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with a cancellation rate greater than 16 percent. Hotels: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels with a star level of 5 have an average nightly rate greater than $180."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    mask = (local["star_level"] == 5) & ~(local["avg_nightly_rate"] > 180)
    truth = bool(mask.empty)

    if truth:
        expl = f"All hotels with a star level of 5 have an average nightly rate greater than $180."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with a star level of 5 and an average nightly rate not greater than $180. Hotels: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most hotels in the dataset have a bookings month greater than 700."""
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
        expl = f"Most hotels have a bookings month greater than 700."
    else:
        expl = f"Not most hotels have a bookings month greater than 700."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a hotel has a staff count greater than 35, then its occupancy rate is greater than 75 percent."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    antecedent = (local["staff_count"] > 35)
    consequent = (local["occupancy_rate"] > 75)
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one hotel in Dallas with a star level of 3."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Dallas")) & (local["star_level"] == 3)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Dallas with a star level of 3."
    else:
        expl = f"No hotels in Dallas have a star level of 3."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels in Miami have a star level of 3."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Miami")) & ~(local["star_level"] == 3)
    truth = bool(mask.empty)

    if truth:
        expl = f"All hotels in Miami have a star level of 3."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels in Miami with a star level not equal to 3. Hotels: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No hotel in the dataset has an average nightly rate less than $130."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"] < 130)
    truth = bool(mask.empty)

    if truth:
        expl = f"No hotels have an average nightly rate less than $130."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with an average nightly rate less than $130. Hotels: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most hotels in the dataset have a staff count greater than 25."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["staff_count"] > 25)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have a staff count greater than 25."
    else:
        expl = f"Not most hotels have a staff count greater than 25."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel has an occupancy rate greater than 80 percent, then its bookings month is greater than 750."""
    needed = ["occupancy_rate", "bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "bookings_month"])

    antecedent = (local["occupancy_rate"] > 80)
    consequent = (local["bookings_month"] > 750)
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
    main("./GPT-3-Tables/table_75.csv")
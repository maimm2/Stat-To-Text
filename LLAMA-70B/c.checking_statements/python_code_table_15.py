import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the table have an occupancy rate between 66.3% and 86.6%."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"].between(66.3, 86.6, inclusive="both"))
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with an average nightly rate greater than $225."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"] > 225)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with average nightly rate greater than $225."
    else:
        expl = f"No hotels found with average nightly rate greater than $225."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels with a star level of 5, their average nightly rate is greater than $173."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 5)
    consequent = (local["avg_nightly_rate"] > 173)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a hotel is located in Seattle, then its staff count is greater than 28."""
    needed = ["city", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    antecedent = (local["city"].astype(str).str.strip().eq("Seattle"))
    consequent = (local["staff_count"] > 28)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most hotels in the table have a cancellation rate between 9% and 15%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["cancellation_rate"].between(9, 15, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have a cancellation rate between 9% and 15%."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} hotels with cancellation rate not between 9% and 15%. Non-compliant hotels: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No hotel in the table has a staff count greater than 46 and an occupancy rate less than 78%."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    mask = ((local["staff_count"] > 46) & (local["occupancy_rate"] < 78))
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels found with staff count greater than 46 and occupancy rate less than 78%."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with staff count greater than 46 and occupancy rate less than 78%. Non-compliant hotels: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with a bookings month greater than 900 have a star level of 5."""
    needed = ["bookings_month", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["bookings_month", "star_level"])

    antecedent = (local["bookings_month"] > 900)
    consequent = (local["star_level"] == 5)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with an occupancy rate less than 70% and a staff count less than 30."""
    needed = ["occupancy_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "staff_count"])

    mask = ((local["occupancy_rate"] < 70) & (local["staff_count"] < 30))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with occupancy rate less than 70% and staff count less than 30."
    else:
        expl = f"No hotels found with occupancy rate less than 70% and staff count less than 30."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels with a star level of 4, their average nightly rate is less than $195."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 4)
    consequent = (local["avg_nightly_rate"] < 195)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a hotel is located in Atlanta, then its average nightly rate is greater than $110."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = (local["city"].astype(str).str.strip().eq("Atlanta"))
    consequent = (local["avg_nightly_rate"] > 110)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Every hotel with a bookings month greater than 800 has a cancellation rate greater than 9%."""
    needed = ["bookings_month", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["bookings_month", "cancellation_rate"])

    antecedent = (local["bookings_month"] > 800)
    consequent = (local["cancellation_rate"] > 9)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all hotels with a staff count greater than 35, their occupancy rate is greater than 80%."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    antecedent = (local["staff_count"] > 35)
    consequent = (local["occupancy_rate"] > 80)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one hotel in the table with a star level of 3 and an occupancy rate greater than 85%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["star_level", "occupancy_rate"])

    mask = ((local["star_level"] == 3) & (local["occupancy_rate"] > 85))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with star level of 3 and occupancy rate greater than 85%."
    else:
        expl = f"No hotels found with star level of 3 and occupancy rate greater than 85%."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No hotel in the table has a cancellation rate less than 8% and a bookings month greater than 700."""
    needed = ["cancellation_rate", "bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate", "bookings_month"])

    mask = ((local["cancellation_rate"] < 8) & (local["bookings_month"] > 700))
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels found with cancellation rate less than 8% and bookings month greater than 700."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with cancellation rate less than 8% and bookings month greater than 700. Non-compliant hotels: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels with an average nightly rate greater than $200 have a star level of 5."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["avg_nightly_rate"] > 200)
    consequent = (local["star_level"] == 5)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most hotels in the table have a staff count between 25 and 40."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["staff_count"].between(25, 40, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have a staff count between 25 and 40."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} hotels with staff count not between 25 and 40. Non-compliant hotels: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a hotel is located in Portland, then its occupancy rate is greater than 68%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = (local["city"].astype(str).str.strip().eq("Portland"))
    consequent = (local["occupancy_rate"] > 68)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one hotel in the table with a bookings month greater than 900 and a cancellation rate less than 12%."""
    needed = ["bookings_month", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["bookings_month", "cancellation_rate"])

    mask = ((local["bookings_month"] > 900) & (local["cancellation_rate"] < 12))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with bookings month greater than 900 and cancellation rate less than 12%."
    else:
        expl = f"No hotels found with bookings month greater than 900 and cancellation rate less than 12%."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all hotels with a star level of 5, their staff count is greater than 25."""
    needed = ["star_level", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["star_level", "staff_count"])

    antecedent = (local["star_level"] == 5)
    consequent = (local["staff_count"] > 25)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Every hotel with an occupancy rate greater than 80% has a bookings month greater than 600."""
    needed = ["occupancy_rate", "bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "bookings_month"])

    antecedent = (local["occupancy_rate"] > 80)
    consequent = (local["bookings_month"] > 600)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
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
    main("./GPT-3-Tables/table_15.csv")
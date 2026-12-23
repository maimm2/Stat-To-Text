import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the table have an occupancy rate between 65.0 and 86.6 percent."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"].between(65.0, 86.6, inclusive="both"))
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with an average nightly rate greater than $200."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"] > 200)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with average nightly rate greater than $200."
    else:
        expl = f"No hotels found with average nightly rate greater than $200."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels with a star level of 4, their average nightly rate is greater than $120."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 4)
    consequent = (local["avg_nightly_rate"] > 120)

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
    """4. If a hotel is in Denver, then its occupancy rate is greater than 70 percent."""
    needed = ["occupancy_rate", "city"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = (local["city"].astype(str).str.strip().eq("Denver"))
    consequent = (local["occupancy_rate"] > 70)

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
    """5. Most hotels in the table have a cancellation rate between 10 and 15 percent."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["cancellation_rate"].between(10, 15, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have a cancellation rate between 10 and 15 percent."
    else:
        expl = f"Not most hotels have a cancellation rate between 10 and 15 percent."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No hotel in the table has a staff count greater than 45 and an occupancy rate less than 70 percent."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    mask = (local["staff_count"] > 45) & (local["occupancy_rate"] < 70)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have a staff count greater than 45 and an occupancy rate less than 70 percent."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels with a star level of 3 have an average nightly rate less than $220."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 3)
    consequent = (local["avg_nightly_rate"] < 220)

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
    """8. There exists at least one hotel in the table with a bookings month greater than 900."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    mask = (local["bookings_month"] > 900)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with bookings month greater than 900."
    else:
        expl = f"No hotels found with bookings month greater than 900."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in Portland, their occupancy rate is greater than 74 percent."""
    needed = ["occupancy_rate", "city"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = (local["city"].astype(str).str.strip().eq("Portland"))
    consequent = (local["occupancy_rate"] > 74)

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
    """10. If a hotel has a star level of 5, then its average nightly rate is greater than $190."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["star_level"] == 5)
    consequent = (local["avg_nightly_rate"] > 190)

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
    """11. Most hotels in the table have a staff count between 20 and 40."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["staff_count"].between(20, 40, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have a staff count between 20 and 40."
    else:
        expl = f"Not most hotels have a staff count between 20 and 40."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in the table has an occupancy rate greater than 80 percent and a cancellation rate less than 9 percent."""
    needed = ["occupancy_rate", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "cancellation_rate"])

    mask = (local["occupancy_rate"] > 80) & (local["cancellation_rate"] < 9)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have an occupancy rate greater than 80 percent and a cancellation rate less than 9 percent."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels with an average nightly rate greater than $180 have a star level of 3 or 4."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = (local["avg_nightly_rate"] > 180)
    consequent = (local["star_level"].isin([3, 4]))

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one hotel in the table with a staff count less than 25 and an occupancy rate greater than 85 percent."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["staff_count", "occupancy_rate"])

    mask = (local["staff_count"] < 25) & (local["occupancy_rate"] > 85)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with staff count less than 25 and occupancy rate greater than 85 percent."
    else:
        expl = f"No hotels found with staff count less than 25 and occupancy rate greater than 85 percent."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all hotels in Austin, their average nightly rate is greater than $160."""
    needed = ["avg_nightly_rate", "city"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = (local["city"].astype(str).str.strip().eq("Austin"))
    consequent = (local["avg_nightly_rate"] > 160)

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
    """16. If a hotel has a bookings month greater than 850, then its occupancy rate is greater than 70 percent."""
    needed = ["bookings_month", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["bookings_month", "occupancy_rate"])

    antecedent = (local["bookings_month"] > 850)
    consequent = (local["occupancy_rate"] > 70)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels in the table have an average nightly rate between $100 and $200."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = (local["avg_nightly_rate"].between(100, 200, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have an average nightly rate between $100 and $200."
    else:
        expl = f"Not most hotels have an average nightly rate between $100 and $200."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No hotel in the table has a star level of 5 and an occupancy rate less than 80 percent."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["star_level", "occupancy_rate"])

    mask = (local["star_level"] == 5) & (local["occupancy_rate"] < 80)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No hotels have a star level of 5 and an occupancy rate less than 80 percent."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels with a cancellation rate less than 10 percent have a star level of 4 or 5."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate", "star_level"])

    antecedent = (local["cancellation_rate"] < 10)
    consequent = (local["star_level"].isin([4, 5]))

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
    """20. There exists at least one hotel in the table with an occupancy rate greater than 85 percent and a staff count less than 30."""
    needed = ["occupancy_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "staff_count"])

    mask = (local["occupancy_rate"] > 85) & (local["staff_count"] < 30)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel with occupancy rate greater than 85 percent and staff count less than 30."
    else:
        expl = f"No hotels found with occupancy rate greater than 85 percent and staff count less than 30."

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
    main("./GPT-3-Tables/table_65.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the dataset have an occupancy rate between 64.5% and 88.4%."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"] >= 64.5) & (local["occupancy_rate"] <= 88.4)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in Phoenix with an occupancy rate greater than 85%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("Phoenix")) & (local["occupancy_rate"] > 85)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Phoenix with occupancy rate greater than 85%."
    else:
        expl = f"No hotels in Phoenix have occupancy rate greater than 85%."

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

    mask = local["avg_nightly_rate"] > 150
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have average nightly rate greater than $150."
    else:
        expl = f"Not most hotels have average nightly rate greater than $150."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a hotel is in Phoenix, then its cancellation rate is greater than 9%."""
    needed = ["city", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Phoenix")
    consequent = local["cancellation_rate"] > 9

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotel in the dataset has a staff count greater than 46."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = local["staff_count"] > 46
    truth = bool(~mask.any())

    if truth:
        expl = f"No hotels have staff count greater than 46."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with staff count greater than 46. Hotels: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels with a star level of 5 have an occupancy rate greater than 78%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["star_level"].astype(int).eq(5)
    consequent = local["occupancy_rate"] > 78

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in Miami with a star level of 3."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Miami")) & (local["star_level"].astype(int).eq(3))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Miami with star level of 3."
    else:
        expl = f"No hotels in Miami have star level of 3."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most hotels in the dataset have a bookings per month count greater than 700."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    mask = local["bookings_month"] > 700
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have bookings per month count greater than 700."
    else:
        expl = f"Not most hotels have bookings per month count greater than 700."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel is in Austin, then its average nightly rate is less than $210."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Austin")
    consequent = local["avg_nightly_rate"] < 210

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All hotels with a cancellation rate less than 10% have a star level of 4 or 5."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    antecedent = local["cancellation_rate"] < 10
    consequent = local["star_level"].astype(int).isin([4, 5])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in Chicago with a star level of 4."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Chicago")) & (local["star_level"].astype(int).eq(4))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Chicago with star level of 4."
    else:
        expl = f"No hotels in Chicago have star level of 4."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel in the dataset has an occupancy rate less than 65% and a star level of 5."""
    needed = ["occupancy_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["occupancy_rate"] < 65) & (local["star_level"].astype(int).eq(5))
    truth = bool(~mask.any())

    if truth:
        expl = f"No hotels have occupancy rate less than 65% and star level of 5."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with occupancy rate less than 65% and star level of 5. Hotels: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels with a staff count greater than 35 have an occupancy rate greater than 70%."""
    needed = ["staff_count", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["staff_count"].astype(int) > 35
    consequent = local["occupancy_rate"] > 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most hotels in the dataset have an average nightly rate less than $230."""
    needed = ["avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    mask = local["avg_nightly_rate"] < 230
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have average nightly rate less than $230."
    else:
        expl = f"Not most hotels have average nightly rate less than $230."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a hotel is in Atlanta, then its average nightly rate is greater than $110."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Atlanta")
    consequent = local["avg_nightly_rate"] > 110

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one hotel in Seattle with a star level of 4."""
    needed = ["city", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    mask = (local["city"].astype(str).str.strip().eq("Seattle")) & (local["star_level"].astype(int).eq(4))
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one hotel in Seattle with star level of 4."
    else:
        expl = f"No hotels in Seattle have star level of 4."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All hotels with a bookings per month count greater than 900 have a star level of 5."""
    needed = ["bookings_month", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    antecedent = local["bookings_month"] > 900
    consequent = local["star_level"].astype(int).eq(5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No hotel in the dataset has a cancellation rate greater than 14% and a star level of 5."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["cancellation_rate"] > 14) & (local["star_level"].astype(int).eq(5))
    truth = bool(~mask.any())

    if truth:
        expl = f"No hotels have cancellation rate greater than 14% and star level of 5."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} hotels with cancellation rate greater than 14% and star level of 5. Hotels: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most hotels in the dataset have a staff count less than 40."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = local["staff_count"] < 40
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most hotels have staff count less than 40."
    else:
        expl = f"Not most hotels have staff count less than 40."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a hotel is in Portland, then its occupancy rate is greater than 80%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Portland")
    consequent = local["occupancy_rate"] > 80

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
    main("./GPT-3-Tables/table_85.csv")
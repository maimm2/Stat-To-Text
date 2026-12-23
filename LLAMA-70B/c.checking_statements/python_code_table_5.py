import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in phoenix have an occupancy rate greater than 70%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("phoenix"))
    applicable = local[mask]
    viol = applicable[~(applicable["occupancy_rate"] > 70)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in atlanta with an occupancy rate greater than 85%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("atlanta"))
    applicable = local[mask]
    viol = applicable[~(applicable["occupancy_rate"] > 85)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found at least one violating row. Violating rows: {preview}."
    else:
        expl = f"No hotels in atlanta have an occupancy rate greater than 85%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most hotels with a star level of 5 have an occupancy rate greater than 80%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    mask = (local["star_level"] == 5)
    applicable = local[mask]
    viol = applicable[~(applicable["occupancy_rate"] > 80)]

    truth = len(applicable) - len(viol) > len(viol)

    if truth:
        expl = f"Most hotels with a star level of 5 have an occupancy rate greater than 80%."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a hotel is in phoenix, then its average nightly rate is less than $130."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("phoenix")
    consequent = local["avg_nightly_rate"] < 130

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
    """5. No hotel with a star level of 3 has an occupancy rate greater than 80%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    mask = (local["star_level"] == 3)
    applicable = local[mask]
    viol = applicable[~(applicable["occupancy_rate"] <= 80)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels with a star level of 3 have an occupancy rate greater than 80%."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All hotels with a staff count greater than 40 have a star level of 5."""
    needed = ["staff_count", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["staff_count", "star_level"])

    mask = (local["staff_count"] > 40)
    applicable = local[mask]
    viol = applicable[~(applicable["star_level"] == 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All hotels with a staff count greater than 40 have a star level of 5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one hotel in denver with a cancellation rate less than 10%."""
    needed = ["city", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["city"].astype(str).str.strip().eq("denver"))
    applicable = local[mask]
    viol = applicable[~(applicable["cancellation_rate"] < 10)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found at least one violating row. Violating rows: {preview}."
    else:
        expl = f"No hotels in denver have a cancellation rate less than 10%."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most hotels with a star level of 4 have an average nightly rate greater than $150."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    mask = (local["star_level"] == 4)
    applicable = local[mask]
    viol = applicable[~(applicable["avg_nightly_rate"] > 150)]

    truth = len(applicable) - len(viol) > len(viol)

    if truth:
        expl = f"Most hotels with a star level of 4 have an average nightly rate greater than $150."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a hotel is in atlanta, then its cancellation rate is greater than 10%."""
    needed = ["city", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("atlanta")
    consequent = local["cancellation_rate"] > 10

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
    """10. All hotels with an occupancy rate greater than 85% have a star level of 5."""
    needed = ["occupancy_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    mask = (local["occupancy_rate"] > 85)
    applicable = local[mask]
    viol = applicable[~(applicable["star_level"] == 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All hotels with an occupancy rate greater than 85% have a star level of 5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one hotel in chicago with a staff count greater than 40."""
    needed = ["city", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    mask = (local["city"].astype(str).str.strip().eq("chicago"))
    applicable = local[mask]
    viol = applicable[~(applicable["staff_count"] > 40)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found at least one violating row. Violating rows: {preview}."
    else:
        expl = f"No hotels in chicago have a staff count greater than 40."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No hotel with a star level of 3 has an average nightly rate greater than $150."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    mask = (local["star_level"] == 3)
    applicable = local[mask]
    viol = applicable[~(applicable["avg_nightly_rate"] <= 150)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels with a star level of 3 have an average nightly rate greater than $150."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most hotels with a star level of 5 have a staff count greater than 35."""
    needed = ["star_level", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["staff_count", "star_level"])

    mask = (local["star_level"] == 5)
    applicable = local[mask]
    viol = applicable[~(applicable["staff_count"] > 35)]

    truth = len(applicable) - len(viol) > len(viol)

    if truth:
        expl = f"Most hotels with a star level of 5 have a staff count greater than 35."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a hotel has a star level of 4, then its occupancy rate is greater than 75%."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate", "star_level"])

    antecedent = local["star_level"] == 4
    consequent = local["occupancy_rate"] > 75

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hotels in phoenix have a cancellation rate less than 15%."""
    needed = ["city", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    mask = (local["city"].astype(str).str.strip().eq("phoenix"))
    applicable = local[mask]
    viol = applicable[~(applicable["cancellation_rate"] < 15)]

    truth = bool(viol.empty)

    if truth:
        expl = f"All hotels in phoenix have a cancellation rate less than 15%."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one hotel in austin with an occupancy rate less than 75%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    mask = (local["city"].astype(str).str.strip().eq("austin"))
    applicable = local[mask]
    viol = applicable[~(applicable["occupancy_rate"] < 75)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found at least one violating row. Violating rows: {preview}."
    else:
        expl = f"No hotels in austin have an occupancy rate less than 75%."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most hotels with a staff count greater than 35 have a star level of 4 or 5."""
    needed = ["staff_count", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["staff_count", "star_level"])

    mask = (local["staff_count"] > 35)
    applicable = local[mask]
    viol = applicable[~((applicable["star_level"] == 4) | (applicable["star_level"] == 5))]

    truth = len(applicable) - len(viol) > len(viol)

    if truth:
        expl = f"Most hotels with a staff count greater than 35 have a star level of 4 or 5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel has a star level of 5, then its average nightly rate is greater than $120."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    antecedent = local["star_level"] == 5
    consequent = local["avg_nightly_rate"] > 120

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No hotel with a star level of 3 has a staff count greater than 40."""
    needed = ["star_level", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["staff_count", "star_level"])

    mask = (local["star_level"] == 3)
    applicable = local[mask]
    viol = applicable[~(applicable["staff_count"] <= 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels with a star level of 3 have a staff count greater than 40."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All hotels with an average nightly rate greater than $200 have a star level of 4 or 5."""
    needed = ["avg_nightly_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate", "star_level"])

    mask = (local["avg_nightly_rate"] > 200)
    applicable = local[mask]
    viol = applicable[~((applicable["star_level"] == 4) | (applicable["star_level"] == 5))]

    truth = bool(viol.empty)

    if truth:
        expl = f"All hotels with an average nightly rate greater than $200 have a star level of 4 or 5."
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
    main("./GPT-3-Tables/table_5.csv")
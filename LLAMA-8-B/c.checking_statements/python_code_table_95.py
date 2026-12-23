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
    """2. There exists at least one hotel in the table with a cancellation rate of 13.4 or higher."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].ge(13.4).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 13.4 or higher."
    else:
        expl = f"No hotels have a cancellation rate of 13.4 or higher."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in the table, if the city is Boston, then the average nightly rate is less than $200."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Boston")
    consequent = local["avg_nightly_rate"] < 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels in the table have an occupancy rate of 80 or higher."""
    needed = ["occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    truth = bool(local["occupancy_rate"].ge(80).mode().values[0] >= 80)

    if truth:
        expl = f"Most hotels have an occupancy rate of 80 or higher."
    else:
        preview = local[local["occupancy_rate"] < 80][["hotel_id", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Most hotels do not have an occupancy rate of 80 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotels in the table have a cancellation rate of 15 or higher and a star level of 3."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] >= 15) & (local["star_level"] == 3)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 15 or higher and a star level of 3."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 15 or higher and a star level of 3. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in Denver, then its average nightly rate is $175 or higher."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Denver")
    consequent = local["avg_nightly_rate"] >= 175

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels in the table with a star level of 4 or higher have an occupancy rate of 80 or higher."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["star_level"] >= 4
    consequent = local["occupancy_rate"] >= 80

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with a cancellation rate of 10 or lower and a star level of 3."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] <= 10) & (local["star_level"] == 3)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 10 or lower and a star level of 3."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 10 or lower and a star level of 3. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in the table, if the city is Atlanta, then the average nightly rate is $150 or higher."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Atlanta")
    consequent = local["avg_nightly_rate"] >= 150

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels in the table have a staff count of 40 or higher."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].ge(40).mode().values[0] >= 40)

    if truth:
        expl = f"Most hotels have a staff count of 40 or higher."
    else:
        preview = local[local["staff_count"] < 40][["hotel_id", "staff_count"]].to_dict(orient="records")
        expl = f"Most hotels do not have a staff count of 40 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No hotels in the table have a cancellation rate of 10 or lower and a star level of 5."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] <= 10) & (local["star_level"] == 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 10 or lower and a star level of 5."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 10 or lower and a star level of 5. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a hotel is in Chicago, then its average nightly rate is $175 or higher."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Chicago")
    consequent = local["avg_nightly_rate"] >= 175

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels in the table with an occupancy rate of 80 or higher have a star level of 3 or higher."""
    needed = ["occupancy_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["occupancy_rate"] >= 80
    consequent = local["star_level"] >= 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "occupancy_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one hotel in the table with a cancellation rate of 8 or lower and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] <= 8) & (local["star_level"] == 4)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 8 or lower and a star level of 4."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 8 or lower and a star level of 4. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all hotels in the table, if the city is Phoenix, then the average nightly rate is $200 or higher."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Phoenix")
    consequent = local["avg_nightly_rate"] >= 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most hotels in the table have a bookings month of 900 or higher."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].ge(900).mode().values[0] >= 900)

    if truth:
        expl = f"Most hotels have a bookings month of 900 or higher."
    else:
        preview = local[local["bookings_month"] < 900][["hotel_id", "bookings_month"]].to_dict(orient="records")
        expl = f"Most hotels do not have a bookings month of 900 or higher. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No hotels in the table have a cancellation rate of 15 or lower and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] <= 15) & (local["star_level"] == 4)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 15 or lower and a star level of 4."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 15 or lower and a star level of 4. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel is in Austin, then its average nightly rate is $120 or higher."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("Austin")
    consequent = local["avg_nightly_rate"] >= 120

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels in the table with a star level of 5 have an occupancy rate of 75 or higher."""
    needed = ["star_level", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["star_level"] == 5
    consequent = local["occupancy_rate"] >= 75

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one hotel in the table with a cancellation rate of 8 or lower and a star level of 3."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["cancellation_rate"] <= 8) & (local["star_level"] == 3)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 8 or lower and a star level of 3."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found hotels with a cancellation rate of 8 or lower and a star level of 3. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_95.csv")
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
        expl = f"Some hotels have a star level less than 3. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 15.1%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(15.1).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 15.1%."
    else:
        expl = f"No hotel has a cancellation rate of 15.1%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in Austin, the average nightly rate is greater than $150."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    austin_hotels = local[local["city"].eq("Austin")]
    truth = bool(austin_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels in Austin, the average nightly rate is greater than $150."
    else:
        preview = austin_hotels[austin_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels in Austin have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most hotels in the table have a staff count of 30 or less."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].le(30).mode().values[0])

    if truth:
        expl = f"Most hotels have a staff count of 30 or less."
    else:
        preview = local[local["staff_count"] > 30][["hotel_id", "staff_count"]].to_dict(orient="records")
        expl = f"Some hotels have a staff count greater than 30. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotels in the table have a cancellation rate of 0%."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].eq(0).any())

    if truth:
        expl = f"No hotel has a cancellation rate of 0%."
    else:
        preview = local[local["cancellation_rate"] == 0][["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Some hotels have a cancellation rate of 0%. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel is in Austin, then its occupancy rate is greater than 70%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].eq("Austin")
    consequent = local["occupancy_rate"].gt(70)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. For all hotels with a star level of 4 or higher, the average nightly rate is greater than $150."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    high_star_hotels = local[local["star_level"].ge(4)]
    truth = bool(high_star_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels with a star level of 4 or higher, the average nightly rate is greater than $150."
    else:
        preview = high_star_hotels[high_star_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels with a star level of 4 or higher have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with a booking month of 790."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].eq(790).any())

    if truth:
        expl = f"There exists at least one hotel with a booking month of 790."
    else:
        expl = f"No hotel has a booking month of 790."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in Seattle, the average nightly rate is greater than $150."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    seattle_hotels = local[local["city"].eq("Seattle")]
    truth = bool(seattle_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels in Seattle, the average nightly rate is greater than $150."
    else:
        preview = seattle_hotels[seattle_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels in Seattle have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels in the table have a cancellation rate of 10% or less."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].le(10).mode().values[0])

    if truth:
        expl = f"Most hotels have a cancellation rate of 10% or less."
    else:
        preview = local[local["cancellation_rate"] > 10][["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Some hotels have a cancellation rate greater than 10%. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a hotel has a cancellation rate of 15.1%, then its occupancy rate is greater than 79.6%."""
    needed = ["cancellation_rate", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["cancellation_rate"].eq(15.1)
    consequent = local["occupancy_rate"].gt(79.6)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all hotels with a staff count of 30 or less, the average nightly rate is greater than $150."""
    needed = ["staff_count", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    low_staff_hotels = local[local["staff_count"].le(30)]
    truth = bool(low_staff_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels with a staff count of 30 or less, the average nightly rate is greater than $150."
    else:
        preview = low_staff_hotels[low_staff_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels with a staff count of 30 or less have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one hotel in the table with a star level of 5."""
    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].ge(5).any())

    if truth:
        expl = f"There exists at least one hotel with a star level of 5."
    else:
        expl = f"No hotel has a star level of 5."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all hotels in Austin, the average nightly rate is greater than $150."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    austin_hotels = local[local["city"].eq("Austin")]
    truth = bool(austin_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels in Austin, the average nightly rate is greater than $150."
    else:
        preview = austin_hotels[austin_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels in Austin have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No hotels in the table have a cancellation rate of 12.9% and a staff count of 40."""
    needed = ["cancellation_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool((local["cancellation_rate"].eq(12.9) & local["staff_count"].eq(40)).any())

    if truth:
        expl = f"No hotel has a cancellation rate of 12.9% and a staff count of 40."
    else:
        preview = local[(local["cancellation_rate"] == 12.9) & (local["staff_count"] == 40)][["hotel_id", "cancellation_rate", "staff_count"]].to_dict(orient="records")
        expl = f"Some hotels have a cancellation rate of 12.9% and a staff count of 40. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a hotel is in Dallas, then its occupancy rate is greater than 77.5%."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].eq("Dallas")
    consequent = local["occupancy_rate"].gt(77.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all hotels with a cancellation rate of 9.0%, the average nightly rate is greater than $130."""
    needed = ["cancellation_rate", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    nine_percent_hotels = local[local["cancellation_rate"].eq(9.0)]
    truth = bool(nine_percent_hotels["avg_nightly_rate"].gt(130).all())

    if truth:
        expl = f"For all hotels with a cancellation rate of 9.0%, the average nightly rate is greater than $130."
    else:
        preview = nine_percent_hotels[nine_percent_hotels["avg_nightly_rate"] <= 130][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels with a cancellation rate of 9.0% have an average nightly rate less than or equal to $130. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one hotel in the table with a booking month of 940."""
    needed = ["bookings_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bookings_month"] = pd.to_numeric(local["bookings_month"], errors="coerce")
    local = local.dropna(subset=["bookings_month"])

    truth = bool(local["bookings_month"].eq(940).any())

    if truth:
        expl = f"There exists at least one hotel with a booking month of 940."
    else:
        expl = f"No hotel has a booking month of 940."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all hotels in Miami, the average nightly rate is greater than $150."""
    needed = ["city", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local = local.dropna(subset=["avg_nightly_rate"])

    miami_hotels = local[local["city"].eq("Miami")]
    truth = bool(miami_hotels["avg_nightly_rate"].gt(150).all())

    if truth:
        expl = f"For all hotels in Miami, the average nightly rate is greater than $150."
    else:
        preview = miami_hotels[miami_hotels["avg_nightly_rate"] <= 150][["hotel_id", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Some hotels in Miami have an average nightly rate less than or equal to $150. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most hotels in the table have a staff count of 26 or less."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].le(26).mode().values[0])

    if truth:
        expl = f"Most hotels have a staff count of 26 or less."
    else:
        preview = local[local["staff_count"] > 26][["hotel_id", "staff_count"]].to_dict(orient="records")
        expl = f"Some hotels have a staff count greater than 26. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_55.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hotels in the table have a star level of 3, 4, or 5."""
    needed = ["star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=["star_level"])

    truth = bool(local["star_level"].isin([3, 4, 5]).all())

    if truth:
        expl = f"All hotels have a star level of 3, 4, or 5."
    else:
        viol = local[~local["star_level"].isin([3, 4, 5])]
        preview = viol[["hotel_id", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with invalid star level. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one hotel in the table with a cancellation rate of 10.1 or higher."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].gt(10.1).any())

    if truth:
        expl = f"There exists at least one hotel with a cancellation rate of 10.1 or higher."
    else:
        expl = f"No hotels have a cancellation rate of 10.1 or higher."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all hotels in the table, if the city is denver, then the occupancy rate is 72.2 or higher."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("denver")
    consequent = local["occupancy_rate"].gt(72.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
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

    truth = bool(local["occupancy_rate"].gt(80).any())

    if truth:
        expl = f"Most hotels have an occupancy rate of 80 or higher."
    else:
        viol = local[~local["occupancy_rate"].gt(80)]
        preview = viol[["hotel_id", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with occupancy rate lower than 80. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No hotels in the table have a cancellation rate of 15.2 or higher and a star level of 3."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].gt(15.2)) & (local["star_level"].eq(3))
    truth = bool(~local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 15.2 or higher and a star level of 3."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 15.2 or higher and a star level of 3. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a hotel has a star level of 5, then its average nightly rate is 150 or higher."""
    needed = ["star_level", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["star_level"].eq(5)
    consequent = local["avg_nightly_rate"].gt(150)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All hotels in the table with a cancellation rate of 10 or higher have a staff count of 29 or higher."""
    needed = ["cancellation_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["cancellation_rate"].gt(10)
    consequent = local["staff_count"].gt(29)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one hotel in the table with a cancellation rate of 14.8 or higher and a star level of 5."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].gt(14.8)) & (local["star_level"].eq(5))
    truth = bool(local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 14.8 or higher and a star level of 5."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 14.8 or higher and a star level of 5. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all hotels in the table, if the city is seattle, then the occupancy rate is 78.9 or higher."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("seattle")
    consequent = local["occupancy_rate"].gt(78.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most hotels in the table have a staff count of 29 or higher."""
    needed = ["staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=["staff_count"])

    truth = bool(local["staff_count"].gt(29).any())

    if truth:
        expl = f"Most hotels have a staff count of 29 or higher."
    else:
        viol = local[~local["staff_count"].gt(29)]
        preview = viol[["hotel_id", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with staff count lower than 29. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No hotels in the table have a cancellation rate of 13.0 or higher and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].gt(13.0)) & (local["star_level"].eq(4))
    truth = bool(~local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 13.0 or higher and a star level of 4."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 13.0 or higher and a star level of 4. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a hotel has a cancellation rate of 10 or higher, then its average nightly rate is 150 or higher."""
    needed = ["cancellation_rate", "avg_nightly_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_nightly_rate"] = pd.to_numeric(local["avg_nightly_rate"], errors="coerce")
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["cancellation_rate"].gt(10)
    consequent = local["avg_nightly_rate"].gt(150)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "avg_nightly_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All hotels in the table with a star level of 5 have a cancellation rate of 10 or higher."""
    needed = ["star_level", "cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["star_level"].eq(5)
    consequent = local["cancellation_rate"].gt(10)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "star_level", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one hotel in the table with a cancellation rate of 14.6 or higher and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].gt(14.6)) & (local["star_level"].eq(4))
    truth = bool(local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 14.6 or higher and a star level of 4."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 14.6 or higher and a star level of 4. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all hotels in the table, if the city is atlanta, then the occupancy rate is 67.2 or lower."""
    needed = ["city", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local = local.dropna(subset=["occupancy_rate"])

    antecedent = local["city"].astype(str).str.strip().eq("atlanta")
    consequent = local["occupancy_rate"].lt(67.2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "city", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most hotels in the table have a cancellation rate of 10 or higher."""
    needed = ["cancellation_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=["cancellation_rate"])

    truth = bool(local["cancellation_rate"].gt(10).any())

    if truth:
        expl = f"Most hotels have a cancellation rate of 10 or higher."
    else:
        viol = local[~local["cancellation_rate"].gt(10)]
        preview = viol[["hotel_id", "cancellation_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate lower than 10. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No hotels in the table have a cancellation rate of 9.4 or lower and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].lt(9.4)) & (local["star_level"].eq(4))
    truth = bool(~local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 9.4 or lower and a star level of 4."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 9.4 or lower and a star level of 4. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a hotel has a cancellation rate of 14.2 or higher, then its occupancy rate is 78.9 or higher."""
    needed = ["cancellation_rate", "occupancy_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["occupancy_rate"] = pd.to_numeric(local["occupancy_rate"], errors="coerce")
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["cancellation_rate"].gt(14.2)
    consequent = local["occupancy_rate"].gt(78.9)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "occupancy_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All hotels in the table with a cancellation rate of 13 or higher have a staff count of 29 or higher."""
    needed = ["cancellation_rate", "staff_count"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["staff_count"] = pd.to_numeric(local["staff_count"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["cancellation_rate"].gt(13)
    consequent = local["staff_count"].gt(29)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["hotel_id", "cancellation_rate", "staff_count"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one hotel in the table with a cancellation rate of 15.1 or higher and a star level of 4."""
    needed = ["cancellation_rate", "star_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cancellation_rate"] = pd.to_numeric(local["cancellation_rate"], errors="coerce")
    local["star_level"] = pd.to_numeric(local["star_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["cancellation_rate"].gt(15.1)) & (local["star_level"].eq(4))
    truth = bool(local[antecedent].empty)

    if truth:
        expl = f"No hotels have a cancellation rate of 15.1 or higher and a star level of 4."
    else:
        viol = local[antecedent]
        preview = viol[["hotel_id", "cancellation_rate", "star_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} hotels with cancellation rate of 15.1 or higher and a star level of 4. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)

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
    import sys
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_15.csv")
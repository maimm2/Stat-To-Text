import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with organic crops have a soil quality index greater than 68."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["organic"]
    viol = local[mask & ~(local["soil_quality_index"] > 68)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with non-organic wheat that has a yield of over 250 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = ~(local["organic"]) & (local["crop_type"].astype(str).str.strip().eq("wheat"))
    viol = local[mask & ~(local["yield_tons"] > 250)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with corn have an acreage of over 90 acres."""
    needed = ["acreage", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"].astype(str).str.strip().eq("corn")
    viol = local[mask & ~(local["acreage"] > 90)]

    truth = len(local[mask]) - len(viol) > len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a farm has rice, then its irrigation hours per week are less than 20."""
    needed = ["irrigation_hours_week", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("rice")
    consequent = local["irrigation_hours_week"] < 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm with soybean has a fertilizer usage of over 600 kg."""
    needed = ["fertilizer_kg", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["crop_type"].astype(str).str.strip().eq("soybean")
    viol = local[mask & (local["fertilizer_kg"] > 600)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a soil quality index of over 80 have organic crops."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["soil_quality_index"] > 80
    viol = local[mask & ~(local["organic"])]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with non-organic rice that has a yield of over 400 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = ~(local["organic"]) & (local["crop_type"].astype(str).str.strip().eq("rice"))
    viol = local[mask & ~(local["yield_tons"] > 400)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most farms with wheat have a yield of over 300 tons."""
    needed = ["yield_tons", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & ~(local["yield_tons"] > 300)]

    truth = len(local[mask]) - len(viol) > len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has organic crops, then its soil quality index is greater than 70."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    antecedent = local["organic"]
    consequent = local["soil_quality_index"] > 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with an acreage of over 150 acres have a yield of over 400 tons."""
    needed = ["yield_tons", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "acreage"])

    mask = local["acreage"] > 150
    viol = local[mask & ~(local["yield_tons"] > 400)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with corn that has a yield of over 300 tons."""
    needed = ["yield_tons", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = local["crop_type"].astype(str).str.strip().eq("corn")
    viol = local[mask & ~(local["yield_tons"] > 300)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No farm with a fertilizer usage of over 900 kg has non-organic crops."""
    needed = ["fertilizer_kg", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["fertilizer_kg"] > 900
    viol = local[mask & ~(local["organic"])]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most farms with a soil quality index of over 75 have a yield of over 350 tons."""
    needed = ["yield_tons", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "soil_quality_index"])

    mask = local["soil_quality_index"] > 75
    viol = local[mask & ~(local["yield_tons"] > 350)]

    truth = len(local[mask]) - len(viol) > len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a farm has soybean, then its irrigation hours per week are less than 16."""
    needed = ["irrigation_hours_week", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("soybean")
    consequent = local["irrigation_hours_week"] < 16

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with organic crops have a fertilizer usage of less than 900 kg."""
    needed = ["fertilizer_kg", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["organic"]
    viol = local[mask & (local["fertilizer_kg"] >= 900)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with wheat that has a yield of over 400 tons."""
    needed = ["yield_tons", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & ~(local["yield_tons"] > 400)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} satisfying rows. Satisfying rows: {preview}."
    else:
        expl = f"No satisfying rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with rice have an acreage of over 100 acres."""
    needed = ["acreage", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"].astype(str).str.strip().eq("rice")
    viol = local[mask & ~(local["acreage"] > 100)]

    truth = len(local[mask]) - len(viol) > len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No farm with a yield of over 450 tons has a soil quality index of less than 70."""
    needed = ["yield_tons", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "soil_quality_index"])

    mask = local["yield_tons"] > 450
    viol = local[mask & (local["soil_quality_index"] < 70)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with a soil quality index of over 78 have a fertilizer usage of over 700 kg."""
    needed = ["fertilizer_kg", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "soil_quality_index"])

    mask = local["soil_quality_index"] > 78
    viol = local[mask & ~(local["fertilizer_kg"] > 700)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a farm has non-organic crops, then its yield is less than 450 tons."""
    needed = ["yield_tons", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    antecedent = ~(local["organic"])
    consequent = local["yield_tons"] < 450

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
    main("./GPT-3-Tables/table_88.csv")
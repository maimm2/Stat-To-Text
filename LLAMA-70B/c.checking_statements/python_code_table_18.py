import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with organic crops have a soil quality index greater than 70."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["organic"] & (local["soil_quality_index"] <= 70)

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with non-organic soybean crops that has an irrigation hours per week greater than 15."""
    needed = ["crop_type", "irrigation_hours_week", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (~local["organic"]) & (local["crop_type"].eq("soybean")) & (local["irrigation_hours_week"] > 15)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with wheat crops have an acreage less than 140."""
    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"].eq("wheat") & (local["acreage"] < 140)

    truth = bool((mask.sum() / len(local[local["crop_type"].eq("wheat")])) > 0.5)

    if truth:
        expl = f"Most farms with wheat crops have an acreage less than 140. Checked {len(local[local['crop_type'].eq('wheat')])} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a farm has a crop type of corn, then its yield tons are less than 450."""
    needed = ["crop_type", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    antecedent = local["crop_type"].eq("corn")
    consequent = local["yield_tons"] < 450

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm with a fertilizer kg greater than 900 has organic crops."""
    needed = ["fertilizer_kg", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["fertilizer_kg"] > 900) & local["organic"]

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a soil quality index greater than 80 have organic crops."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["soil_quality_index"] > 80) & (~local["organic"])

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with non-organic rice crops that has a yield tons greater than 380."""
    needed = ["crop_type", "yield_tons", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (~local["organic"]) & (local["crop_type"].eq("rice")) & (local["yield_tons"] > 380)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most farms with soybean crops have an irrigation hours per week greater than 12."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["crop_type"].eq("soybean") & (local["irrigation_hours_week"] > 12)

    truth = bool((mask.sum() / len(local[local["crop_type"].eq("soybean")])) > 0.5)

    if truth:
        expl = f"Most farms with soybean crops have an irrigation hours per week greater than 12. Checked {len(local[local['crop_type'].eq('soybean')])} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has a crop type of wheat, then its fertilizer kg is greater than 700."""
    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    antecedent = local["crop_type"].eq("wheat")
    consequent = local["fertilizer_kg"] > 700

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with an acreage greater than 140 have a yield tons greater than 300."""
    needed = ["acreage", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["acreage", "yield_tons"])

    mask = (local["acreage"] > 140) & (local["yield_tons"] <= 300)

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with organic corn crops that has a soil quality index greater than 75."""
    needed = ["crop_type", "soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["organic"] & (local["crop_type"].eq("corn")) & (local["soil_quality_index"] > 75)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No farm with a yield tons less than 300 has organic crops."""
    needed = ["yield_tons", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["yield_tons"] < 300) & local["organic"]

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most farms with non-organic crops have a fertilizer kg greater than 700."""
    needed = ["fertilizer_kg", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (~local["organic"]) & (local["fertilizer_kg"] > 700)

    truth = bool((mask.sum() / len(local[~local["organic"]])) > 0.5)

    if truth:
        expl = f"Most farms with non-organic crops have a fertilizer kg greater than 700. Checked {len(local[~local['organic']])} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a farm has a crop type of rice, then its irrigation hours per week is less than 18."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    antecedent = local["crop_type"].eq("rice")
    consequent = local["irrigation_hours_week"] < 18

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with a soil quality index less than 70 have non-organic crops."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["soil_quality_index"] < 70) & local["organic"]

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with organic soybean crops that has a yield tons greater than 420."""
    needed = ["crop_type", "yield_tons", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["organic"] & (local["crop_type"].eq("soybean")) & (local["yield_tons"] > 420)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with an acreage less than 100 have a yield tons less than 400."""
    needed = ["acreage", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["acreage", "yield_tons"])

    mask = (local["acreage"] < 100) & (local["yield_tons"] < 400)

    truth = bool((mask.sum() / len(local[local["acreage"] < 100])) > 0.5)

    if truth:
        expl = f"Most farms with an acreage less than 100 have a yield tons less than 400. Checked {len(local[local['acreage'] < 100])} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a farm has a fertilizer kg less than 700, then its crop type is not wheat."""
    needed = ["fertilizer_kg", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    antecedent = local["fertilizer_kg"] < 700
    consequent = ~(local["crop_type"].eq("wheat"))

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with a yield tons greater than 450 have an irrigation hours per week greater than 15."""
    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    mask = (local["yield_tons"] > 450) & (local["irrigation_hours_week"] <= 15)

    truth = bool(mask.any() == False)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one farm with non-organic corn crops that has a soil quality index greater than 75."""
    needed = ["crop_type", "soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (~local["organic"]) & (local["crop_type"].eq("corn")) & (local["soil_quality_index"] > 75)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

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
    main("./GPT-3-Tables/table_18.csv")
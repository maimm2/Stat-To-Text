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

    mask = local["organic"] & (local["soil_quality_index"] <= 68)

    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with non-organic soybean crops that has a yield of over 400 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["crop_type"] == "soybean") & (~local["organic"]) & (local["yield_tons"] > 400)

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with non-organic soybean crops that has a yield of over 400 tons."
    else:
        expl = f"No farms with non-organic soybean crops that have a yield of over 400 tons."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with corn crops have an acreage greater than 100 acres."""
    needed = ["acreage", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"] == "corn"

    applicable = local[mask]
    viol = applicable[applicable["acreage"] <= 100]

    truth = bool(len(applicable) == 0) or (len(viol) / len(applicable)) < 0.5

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a farm has a soil quality index greater than 78, then it uses organic crops."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    antecedent = local["soil_quality_index"] > 78
    consequent = local["organic"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm with rice crops has an irrigation hours per week greater than 18."""
    needed = ["irrigation_hours_week", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = (local["crop_type"] == "rice") & (local["irrigation_hours_week"] > 18)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with wheat crops have a fertilizer usage less than 800 kg."""
    needed = ["fertilizer_kg", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = (local["crop_type"] == "wheat") & (local["fertilizer_kg"] >= 800)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with non-organic rice crops that has a yield of over 350 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["crop_type"] == "rice") & (~local["organic"]) & (local["yield_tons"] > 350)

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with non-organic rice crops that has a yield of over 350 tons."
    else:
        expl = f"No farms with non-organic rice crops that have a yield of over 350 tons."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most farms with soybean crops have an irrigation hours per week greater than 12."""
    needed = ["irrigation_hours_week", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["crop_type"] == "soybean"

    applicable = local[mask]
    viol = applicable[applicable["irrigation_hours_week"] <= 12]

    truth = bool(len(applicable) == 0) or (len(viol) / len(applicable)) < 0.5

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has an acreage greater than 120 acres, then it uses organic crops."""
    needed = ["acreage", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    antecedent = local["acreage"] > 120
    consequent = local["organic"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with corn crops have a yield greater than 380 tons."""
    needed = ["yield_tons", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = (local["crop_type"] == "corn") & (local["yield_tons"] <= 380)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with organic wheat crops that has a yield of over 390 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["crop_type"] == "wheat") & (local["organic"]) & (local["yield_tons"] > 390)

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with organic wheat crops that has a yield of over 390 tons."
    else:
        expl = f"No farms with organic wheat crops that have a yield of over 390 tons."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No farm with non-organic crops has a soil quality index greater than 78."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (~local["organic"]) & (local["soil_quality_index"] > 78)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most farms with rice crops have a fertilizer usage less than 750 kg."""
    needed = ["fertilizer_kg", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["crop_type"] == "rice"

    applicable = local[mask]
    viol = applicable[applicable["fertilizer_kg"] >= 750]

    truth = bool(len(applicable) == 0) or (len(viol) / len(applicable)) < 0.5

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a farm has a fertilizer usage greater than 900 kg, then it has a yield greater than 400 tons."""
    needed = ["fertilizer_kg", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "yield_tons"])

    antecedent = local["fertilizer_kg"] > 900
    consequent = local["yield_tons"] > 400

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with organic crops have a soil quality index greater than 69."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["organic"]) & (local["soil_quality_index"] <= 69)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with non-organic corn crops that has a yield of over 400 tons."""
    needed = ["yield_tons", "crop_type", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["crop_type"] == "corn") & (~local["organic"]) & (local["yield_tons"] > 400)

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with non-organic corn crops that has a yield of over 400 tons."
    else:
        expl = f"No farms with non-organic corn crops that have a yield of over 400 tons."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with soybean crops have an acreage greater than 90 acres."""
    needed = ["acreage", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"] == "soybean"

    applicable = local[mask]
    viol = applicable[applicable["acreage"] <= 90]

    truth = bool(len(applicable) == 0) or (len(viol) / len(applicable)) < 0.5

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a farm has an irrigation hours per week greater than 15, then it has a yield greater than 380 tons."""
    needed = ["irrigation_hours_week", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week", "yield_tons"])

    antecedent = local["irrigation_hours_week"] > 15
    consequent = local["yield_tons"] > 380

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No farm with wheat crops has an acreage greater than 140 acres."""
    needed = ["acreage", "crop_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = (local["crop_type"] == "wheat") & (local["acreage"] > 140)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All farms with organic crops have a fertilizer usage greater than 600 kg."""
    needed = ["fertilizer_kg", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    local["organic"] = local["organic"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    mask = (local["organic"]) & (local["fertilizer_kg"] <= 600)

    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_98.csv")
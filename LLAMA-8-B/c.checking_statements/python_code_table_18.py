import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with soybean crops have an acreage greater than 86."""

    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("soybean")
    consequent = local["acreage"] > 86

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "crop_type", "acreage", "acreage"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with a soil quality index greater than 80."""

    needed = ["soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    consequent = local["soil_quality_index"] > 80

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["farm_id", "soil_quality_index"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with irrigation hours per week greater than 15 have a yield tons greater than 385.8."""

    needed = ["irrigation_hours_week", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week", "yield_tons"])

    antecedent = local["irrigation_hours_week"] > 15
    consequent = local["yield_tons"] > 385.8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "irrigation_hours_week", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No farms with organic farming have a fertilizer kg greater than 829."""

    needed = ["organic", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    antecedent = local["organic"].astype(str).str.strip().eq("yes")
    consequent = local["fertilizer_kg"] <= 829

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "organic", "fertilizer_kg"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a farm has a soil quality index greater than 74.5, then it has a yield tons greater than 278.7."""

    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    antecedent = local["soil_quality_index"] > 74.5
    consequent = local["yield_tons"] > 278.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "soil_quality_index", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a yield tons greater than 385.8 have an irrigation hours week greater than 11.4."""

    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    antecedent = local["yield_tons"] > 385.8
    consequent = local["irrigation_hours_week"] > 11.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "yield_tons", "irrigation_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with a crop type of wheat and an acreage of 136."""

    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    antecedent = (local["crop_type"].astype(str).str.strip().eq("wheat") & (local["acreage"] == 136))

    viol = local[~antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["farm_id", "crop_type", "acreage"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all farms with a fertilizer kg greater than 626, their soil quality index is greater than 70.4."""

    needed = ["fertilizer_kg", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "soil_quality_index"])

    antecedent = local["fertilizer_kg"] > 626
    consequent = local["soil_quality_index"] > 70.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "fertilizer_kg", "soil_quality_index"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has a crop type of soybean, then it has an irrigation hours week greater than 11.0."""

    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("soybean")
    consequent = local["irrigation_hours_week"] > 11.0

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "crop_type", "irrigation_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most farms with a soil quality index greater than 70 have a yield tons greater than 385.8."""

    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    antecedent = local["soil_quality_index"] > 70
    consequent = local["yield_tons"] > 385.8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "soil_quality_index", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No farms with a crop type of rice have a fertilizer kg greater than 881."""

    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("rice")
    consequent = local["fertilizer_kg"] <= 881

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "crop_type", "fertilizer_kg"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a farm has an acreage of 150, then it has a yield tons greater than 311.6."""

    needed = ["acreage", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["acreage", "yield_tons"])

    antecedent = local["acreage"] == 150
    consequent = local["yield_tons"] > 311.6

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "acreage", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All farms with a yield tons greater than 385.6 have an irrigation hours week greater than 15.2."""

    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    antecedent = local["yield_tons"] > 385.6
    consequent = local["irrigation_hours_week"] > 15.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "yield_tons", "irrigation_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one farm with a soil quality index of 80.8."""

    needed = ["soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    consequent = local["soil_quality_index"] == 80.8

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["farm_id", "soil_quality_index"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all farms with a fertilizer kg greater than 790, their soil quality index is greater than 73.7."""

    needed = ["fertilizer_kg", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "soil_quality_index"])

    antecedent = local["fertilizer_kg"] > 790
    consequent = local["soil_quality_index"] > 73.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "fertilizer_kg", "soil_quality_index"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a farm has a crop type of corn, then it has an irrigation hours week greater than 11.6."""

    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("corn")
    consequent = local["irrigation_hours_week"] > 11.6

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "crop_type", "irrigation_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with a soil quality index greater than 70 have a yield tons greater than 385.8."""

    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    antecedent = local["soil_quality_index"] > 70
    consequent = local["yield_tons"] > 385.8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "soil_quality_index", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No farms with a crop type of soybean have a fertilizer kg greater than 1003."""

    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("soybean")
    consequent = local["fertilizer_kg"] <= 1003

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "crop_type", "fertilizer_kg"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a farm has a soil quality index greater than 69.6, then it has a yield tons greater than 347.6."""

    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    antecedent = local["soil_quality_index"] > 69.6
    consequent = local["yield_tons"] > 347.6

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "soil_quality_index", "yield_tons"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All farms with a yield tons greater than 385.8 have an irrigation hours week greater than 11.4."""

    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    antecedent = local["yield_tons"] > 385.8
    consequent = local["irrigation_hours_week"] > 11.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["farm_id", "yield_tons", "irrigation_hours_week"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_18.csv")
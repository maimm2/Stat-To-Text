import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with organic farming practices have a soil quality index above 67.8."""

    needed = ["organic", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    viol = local[(local["organic"] == "Yes") & (local["soil_quality_index"] <= 67.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm that grows soybean and has an irrigation hours per week of 14.8."""

    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    viol = local[(local["crop_type"] == "Soybean") & (local["irrigation_hours_week"] != 14.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with a yield tons above 400 have a fertilizer kg above 800."""

    needed = ["yield_tons", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "fertilizer_kg"])

    viol = local[(local["yield_tons"] > 400) & (local["fertilizer_kg"] <= 800)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No farms with a soil quality index above 80 have organic farming practices."""

    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    viol = local[(local["soil_quality_index"] > 80) & (local["organic"] == "Yes")]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a farm grows rice, then its acreage is above 75."""

    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("Rice")
    consequent = local["acreage"] > 75

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a fertilizer kg above 1000 have a soil quality index above 71.1."""

    needed = ["fertilizer_kg", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "soil_quality_index"])

    viol = local[(local["fertilizer_kg"] > 1000) & (local["soil_quality_index"] <= 71.1)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm that grows corn and has an irrigation hours per week of 11.7."""

    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    viol = local[(local["crop_type"] == "Corn") & (local["irrigation_hours_week"] != 11.7)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all farms with a yield tons above 450, their acreage is above 100."""

    needed = ["yield_tons", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "acreage"])

    viol = local[(local["yield_tons"] > 450) & (local["acreage"] <= 100)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has organic farming practices, then its soil quality index is above 72.2."""

    needed = ["organic", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    antecedent = local["organic"].astype(str).str.strip().eq("Yes")
    consequent = local["soil_quality_index"] > 72.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most farms with a soil quality index above 75 have a fertilizer kg above 900."""

    needed = ["soil_quality_index", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "fertilizer_kg"])

    viol = local[(local["soil_quality_index"] > 75) & (local["fertilizer_kg"] <= 900)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No farms with a yield tons above 400 have an irrigation hours per week of 10.5."""

    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    viol = local[(local["yield_tons"] > 400) & (local["irrigation_hours_week"] == 10.5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a farm grows soybean, then its yield tons is above 300."""

    needed = ["crop_type", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("Soybean")
    consequent = local["yield_tons"] > 300

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All farms with a fertilizer kg above 1000 have an irrigation hours per week above 12.7."""

    needed = ["fertilizer_kg", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "irrigation_hours_week"])

    viol = local[(local["fertilizer_kg"] > 1000) & (local["irrigation_hours_week"] <= 12.7)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one farm that grows wheat and has an irrigation hours per week of 18.7."""

    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    viol = local[(local["crop_type"] == "Wheat") & (local["irrigation_hours_week"] != 18.7)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all farms with a soil quality index above 80, their fertilizer kg is above 1023."""

    needed = ["soil_quality_index", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "fertilizer_kg"])

    viol = local[(local["soil_quality_index"] > 80) & (local["fertilizer_kg"] <= 1023)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a farm has a soil quality index above 72.4, then its fertilizer kg is above 957."""

    needed = ["soil_quality_index", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "fertilizer_kg"])

    antecedent = local["soil_quality_index"] > 72.4
    consequent = local["fertilizer_kg"] > 957

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with a yield tons above 400 have a soil quality index above 72.6."""

    needed = ["yield_tons", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "soil_quality_index"])

    viol = local[(local["yield_tons"] > 400) & (local["soil_quality_index"] <= 72.6)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No farms with a yield tons above 450 have an irrigation hours per week of 11.5."""

    needed = ["yield_tons", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "irrigation_hours_week"])

    viol = local[(local["yield_tons"] > 450) & (local["irrigation_hours_week"] == 11.5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a farm grows corn, then its yield tons is above 260."""

    needed = ["crop_type", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    antecedent = local["crop_type"].astype(str).str.strip().eq("Corn")
    consequent = local["yield_tons"] > 260

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All farms with a fertilizer kg above 1000 have a soil quality index above 75."""

    needed = ["fertilizer_kg", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "soil_quality_index"])

    viol = local[(local["fertilizer_kg"] > 1000) & (local["soil_quality_index"] <= 75)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_58.csv")
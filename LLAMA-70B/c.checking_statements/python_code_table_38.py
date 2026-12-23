import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with wheat as the crop type have an acreage of less than 150 acres."""
    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & ~(local["acreage"] < 150)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with corn as the crop type that has an irrigation hours per week of more than 19 hours."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["crop_type"].astype(str).str.strip().eq("corn")
    viol = local[mask & (local["irrigation_hours_week"] > 19)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with organic farming have a soil quality index of more than 70."""
    needed = ["organic", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = organic_yes
    viol = local[mask & ~(local["soil_quality_index"] > 70)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a farm has a fertilizer usage of more than 900 kg, then it has a yield of more than 350 tons."""
    needed = ["fertilizer_kg", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "yield_tons"])

    antecedent = local["fertilizer_kg"] > 900
    consequent = local["yield_tons"] > 350

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm with soybean as the crop type has an irrigation hours per week of more than 17 hours."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["crop_type"].astype(str).str.strip().eq("soybean")
    viol = local[mask & (local["irrigation_hours_week"] > 17)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a soil quality index of more than 80 have a yield of more than 300 tons."""
    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    mask = local["soil_quality_index"] > 80
    viol = local[mask & ~(local["yield_tons"] > 300)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with wheat as the crop type that has an acreage of more than 100 acres."""
    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & (local["acreage"] > 100)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most farms with non-organic farming have a soil quality index of more than 80."""
    needed = ["organic", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_no = ~(col_norm.isin(["yes", "y", "true", "t", "1"]))
    mask = organic_no
    viol = local[mask & ~(local["soil_quality_index"] > 80)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has an irrigation hours per week of more than 15 hours, then it has a yield of more than 250 tons."""
    needed = ["irrigation_hours_week", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week", "yield_tons"])

    antecedent = local["irrigation_hours_week"] > 15
    consequent = local["yield_tons"] > 250

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with corn as the crop type have a fertilizer usage of more than 600 kg."""
    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["crop_type"].astype(str).str.strip().eq("corn")
    viol = local[mask & ~(local["fertilizer_kg"] > 600)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with soybean as the crop type that has a yield of less than 250 tons."""
    needed = ["crop_type", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = local["crop_type"].astype(str).str.strip().eq("soybean")
    viol = local[mask & (local["yield_tons"] < 250)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most farms with organic farming have a fertilizer usage of less than 1000 kg."""
    needed = ["organic", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = organic_yes
    viol = local[mask & ~(local["fertilizer_kg"] < 1000)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a farm has a soil quality index of more than 75, then it has a yield of more than 200 tons."""
    needed = ["soil_quality_index", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index", "yield_tons"])

    antecedent = local["soil_quality_index"] > 75
    consequent = local["yield_tons"] > 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No farm with wheat as the crop type has a fertilizer usage of more than 1000 kg."""
    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & (local["fertilizer_kg"] > 1000)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with an acreage of more than 120 acres have a yield of more than 300 tons."""
    needed = ["acreage", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["acreage", "yield_tons"])

    mask = local["acreage"] > 120
    viol = local[mask & ~(local["yield_tons"] > 300)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with corn as the crop type that has a soil quality index of less than 80."""
    needed = ["crop_type", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    mask = local["crop_type"].astype(str).str.strip().eq("corn")
    viol = local[mask & (local["soil_quality_index"] < 80)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with non-organic farming have a yield of more than 300 tons."""
    needed = ["organic", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_no = ~(col_norm.isin(["yes", "y", "true", "t", "1"]))
    mask = organic_no
    viol = local[mask & ~(local["yield_tons"] > 300)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a farm has a yield of more than 400 tons, then it has an acreage of more than 100 acres."""
    needed = ["yield_tons", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "acreage"])

    antecedent = local["yield_tons"] > 400
    consequent = local["acreage"] > 100

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with soybean as the crop type have an irrigation hours per week of less than 18 hours."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["crop_type"].astype(str).str.strip().eq("soybean")
    viol = local[mask & ~(local["irrigation_hours_week"] < 18)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one farm with wheat as the crop type that has a fertilizer usage of less than 700 kg."""
    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["crop_type"].astype(str).str.strip().eq("wheat")
    viol = local[mask & (local["fertilizer_kg"] < 700)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."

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
    main("./GPT-3-Tables/table_38.csv")
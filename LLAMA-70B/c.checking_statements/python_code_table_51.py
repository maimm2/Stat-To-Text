import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a cholesterol level greater than 170 mg/dL."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] > 170
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with asthma who is 31 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    mask = asthma & (local["age"] == 31)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found at least one matching row. Matching row: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most individuals in the table have a systolic blood pressure greater than 120."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] > 120
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an individual has hypertension, then their systolic blood pressure is greater than 140."""
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    consequent = local["bp_systolic"] > 140
    viol = local[hypertension & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No individual in the table has a diastolic blood pressure less than 70."""
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] < 70
    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All individuals who are smokers have a BMI greater than 20."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])
    consequent = local["bmi"] > 20
    viol = local[smoker_yes & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[smoker_yes])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one individual with diabetes who is 22 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    mask = diabetes & (local["age"] == 22)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found at least one matching row. Matching row: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most individuals in the table have a BMI greater than 25."""
    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    mask = local["bmi"] > 25
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an individual has arthritis, then their age is greater than 70."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    consequent = local["age"] > 70
    viol = local[arthritis & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[arthritis])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All individuals with a BMI less than 25 have a systolic blood pressure less than 130."""
    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"] < 25
    consequent = local["bp_systolic"] < 130
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one individual with migraine who is 35 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    mask = migraine & (local["age"] == 35)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found at least one matching row. Matching row: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No individual in the table has a cholesterol level less than 190 mg/dL."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] < 190
    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All individuals who are non-smokers have a BMI less than 32."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])
    consequent = local["bmi"] < 32
    viol = local[non_smoker & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[non_smoker])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most individuals in the table have a diastolic blood pressure greater than 80."""
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] > 80
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If an individual has asthma, then their systolic blood pressure is greater than 150."""
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    consequent = local["bp_systolic"] > 150
    viol = local[asthma & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one individual with hypertension who is 43 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    mask = hypertension & (local["age"] == 43)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found at least one matching row. Matching row: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All individuals with a systolic blood pressure greater than 150 have a cholesterol level greater than 200 mg/dL."""
    needed = ["bp_systolic", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bp_systolic", "cholesterol_mg_dl"])

    antecedent = local["bp_systolic"] > 150
    consequent = local["cholesterol_mg_dl"] > 200
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No individual in the table has a BMI greater than 32 and is a non-smoker."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])
    mask = non_smoker & (local["bmi"] > 32)
    truth = bool(mask.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most individuals in the table have a systolic blood pressure less than 160."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] < 160
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If an individual has diabetes, then their age is less than 60."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    consequent = local["age"] < 60
    viol = local[diabetes & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes])} applicable rows."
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
    main("./GPT-3-Tables/table_51.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a systolic blood pressure between 112 and 156 mmHg."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = (local["bp_systolic"].between(112, 156, inclusive="both"))
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with a diagnosis of asthma who is a non-smoker."""
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((asthma & non_smoker).any())

    if truth:
        expl = f"Found at least one individual with asthma who is a non-smoker."
    else:
        expl = f"No individuals with asthma who are non-smokers found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of diabetes, their cholesterol level is greater than 190 mg/dL."""
    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    applicable = local[diabetes]
    viol = local[(diabetes) & ~(local["cholesterol_mg_dl"] > 190)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an individual has a diagnosis of hypertension, then their age is greater than 70 years."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    consequent = local["age"] > 70

    viol = local[hypertension & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most individuals in the table have a BMI greater than 25."""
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
        expl = f"Most individuals have a BMI greater than 25."
    else:
        expl = f"Most individuals do not have a BMI greater than 25."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No individual in the table has a diastolic blood pressure greater than 98 mmHg and is a non-smoker."""
    needed = ["bp_diastolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])
    viol = local[(local["bp_diastolic"] > 98) & non_smoker]

    truth = bool(viol.empty)

    if truth:
        expl = f"No individuals have a diastolic blood pressure greater than 98 mmHg and are non-smokers."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All individuals with a BMI less than 25 have a diagnosis of diabetes or hypertension."""
    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_or_hypertension = diagnosis_norm.isin(["diabetes", "hypertension"])
    applicable = local[local["bmi"] < 25]
    viol = local[(local["bmi"] < 25) & ~(diabetes_or_hypertension)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one individual with a diagnosis of arthritis who is a smoker."""
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((arthritis & smoker).any())

    if truth:
        expl = f"Found at least one individual with arthritis who is a smoker."
    else:
        expl = f"No individuals with arthritis who are smokers found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all individuals with a systolic blood pressure greater than 140 mmHg, their age is greater than 40 years."""
    needed = ["bp_systolic", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bp_systolic", "age"])

    applicable = local[local["bp_systolic"] > 140]
    viol = local[(local["bp_systolic"] > 140) & ~(local["age"] > 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an individual has a diagnosis of migraine, then their cholesterol level is greater than 230 mg/dL."""
    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    consequent = local["cholesterol_mg_dl"] > 230

    viol = local[migraine & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[migraine])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most individuals in the table with a diagnosis of arthritis are non-smokers."""
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])

    mask = non_smoker
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most individuals with arthritis are non-smokers."
    else:
        expl = f"Most individuals with arthritis are not non-smokers."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All individuals with a cholesterol level less than 180 mg/dL have a diagnosis of arthritis."""
    needed = ["cholesterol_mg_dl", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    applicable = local[local["cholesterol_mg_dl"] < 180]
    viol = local[(local["cholesterol_mg_dl"] < 180) & ~(arthritis)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one individual with a diagnosis of diabetes who is a smoker and has a BMI greater than 30."""
    needed = ["diagnosis", "smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((diabetes & smoker & (local["bmi"] > 30)).any())

    if truth:
        expl = f"Found at least one individual with diabetes who is a smoker and has a BMI greater than 30."
    else:
        expl = f"No individuals with diabetes who are smokers and have a BMI greater than 30 found."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No individual in the table has a systolic blood pressure less than 120 mmHg and is a smoker."""
    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker = smoker_norm.isin(["yes", "y", "true", "t", "1"])
    viol = local[(local["bp_systolic"] < 120) & smoker]

    truth = bool(viol.empty)

    if truth:
        expl = f"No individuals have a systolic blood pressure less than 120 mmHg and are smokers."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all individuals with a BMI greater than 30, their age is greater than 40 years."""
    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])

    applicable = local[local["bmi"] > 30]
    viol = local[(local["bmi"] > 30) & ~(local["age"] > 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If an individual has a diagnosis of asthma, then their age is less than 50 years."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    consequent = local["age"] < 50

    viol = local[asthma & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most individuals in the table with a diagnosis of diabetes have a cholesterol level greater than 200 mg/dL."""
    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    mask = local["cholesterol_mg_dl"] > 200
    truth = bool(mask.sum() > len(local[diabetes]) / 2)

    if truth:
        expl = f"Most individuals with diabetes have a cholesterol level greater than 200 mg/dL."
    else:
        expl = f"Most individuals with diabetes do not have a cholesterol level greater than 200 mg/dL."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All individuals with a diastolic blood pressure greater than 80 mmHg have a systolic blood pressure greater than 120 mmHg."""
    needed = ["bp_diastolic", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic", "bp_systolic"])

    applicable = local[local["bp_diastolic"] > 80]
    viol = local[(local["bp_diastolic"] > 80) & ~(local["bp_systolic"] > 120)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one individual with a diagnosis of arthritis who has a BMI less than 30 and is a non-smoker."""
    needed = ["diagnosis", "bmi", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    non_smoker = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((arthritis & non_smoker & (local["bmi"] < 30)).any())

    if truth:
        expl = f"Found at least one individual with arthritis who has a BMI less than 30 and is a non-smoker."
    else:
        expl = f"No individuals with arthritis who have a BMI less than 30 and are non-smokers found."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all individuals with a cholesterol level greater than 240 mg/dL, their age is greater than 50 years."""
    needed = ["cholesterol_mg_dl", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl", "age"])

    applicable = local[local["cholesterol_mg_dl"] > 240]
    viol = local[(local["cholesterol_mg_dl"] > 240) & ~(local["age"] > 50)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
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
    main("./GPT-3-Tables/table_1.csv")
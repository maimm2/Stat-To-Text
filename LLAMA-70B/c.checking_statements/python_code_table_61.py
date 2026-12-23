import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a systolic blood pressure between 112 and 151 mmHg."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = (local["bp_systolic"] >= 112) & (local["bp_systolic"] <= 151)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with a diagnosis of hypertension who is a smoker."""
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((hypertension & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with hypertension who is a smoker."
    else:
        expl = f"No individuals with hypertension who are smokers found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of arthritis, their age is greater than 22 years."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")

    applicable = local[arthritis]
    viol = local[arthritis & ~(local["age"] > 22)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an individual has a diagnosis of asthma, then their age is less than 38 years."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")

    antecedent = asthma
    consequent = local["age"] < 38

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most individuals in the table have a cholesterol level greater than 200 mg/dL."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] > 200
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most individuals have a cholesterol level greater than 200 mg/dL."
    else:
        expl = f"Most individuals do not have a cholesterol level greater than 200 mg/dL."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No individual in the table has a diastolic blood pressure greater than 97 mmHg and is a smoker."""
    needed = ["bp_diastolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    viol = local[(local["bp_diastolic"] > 97) & smoker_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No individuals have a diastolic blood pressure greater than 97 mmHg and are smokers."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All individuals with a BMI greater than 33 have a diagnosis of either diabetes or hypertension."""
    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_or_hypertension = diagnosis_norm.isin(["diabetes", "hypertension"])

    applicable = local[local["bmi"] > 33]
    viol = local[(local["bmi"] > 33) & ~(diabetes_or_hypertension)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one individual with a diagnosis of migraine who is a smoker."""
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    truth = bool((migraine & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with migraine who is a smoker."
    else:
        expl = f"No individuals with migraine who are smokers found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all individuals with a systolic blood pressure greater than 140 mmHg, their diastolic blood pressure is greater than 75 mmHg."""
    needed = ["bp_systolic", "bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic", "bp_diastolic"])

    applicable = local[local["bp_systolic"] > 140]
    viol = local[(local["bp_systolic"] > 140) & ~(local["bp_diastolic"] > 75)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an individual has a diagnosis of arthritis, then their BMI is less than 34."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")

    antecedent = arthritis
    consequent = local["bmi"] < 34

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most individuals in the table have a systolic blood pressure greater than 120 mmHg."""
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
        expl = f"Most individuals have a systolic blood pressure greater than 120 mmHg."
    else:
        expl = f"Most individuals do not have a systolic blood pressure greater than 120 mmHg."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No individual in the table has a cholesterol level less than 175 mg/dL and is a smoker."""
    needed = ["cholesterol_mg_dl", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    viol = local[(local["cholesterol_mg_dl"] < 175) & smoker_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No individuals have a cholesterol level less than 175 mg/dL and are smokers."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All individuals with a diagnosis of hypertension have a systolic blood pressure greater than 140 mmHg."""
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")

    applicable = local[hypertension]
    viol = local[hypertension & ~(local["bp_systolic"] > 140)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one individual with a diagnosis of asthma who has a BMI less than 25."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")

    truth = bool((asthma & (local["bmi"] < 25)).any())

    if truth:
        expl = f"Found at least one individual with asthma who has a BMI less than 25."
    else:
        expl = f"No individuals with asthma who have a BMI less than 25 found."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all individuals with a diastolic blood pressure greater than 85 mmHg, their systolic blood pressure is greater than 130 mmHg."""
    needed = ["bp_diastolic", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic", "bp_systolic"])

    applicable = local[local["bp_diastolic"] > 85]
    viol = local[(local["bp_diastolic"] > 85) & ~(local["bp_systolic"] > 130)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If an individual is a smoker, then their BMI is greater than 22."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    antecedent = smoker_yes
    consequent = local["bmi"] > 22

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most individuals in the table have a diastolic blood pressure greater than 75 mmHg."""
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] > 75
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most individuals have a diastolic blood pressure greater than 75 mmHg."
    else:
        expl = f"Most individuals do not have a diastolic blood pressure greater than 75 mmHg."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No individual in the table has a systolic blood pressure less than 120 mmHg and has a diagnosis of hypertension."""
    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")

    viol = local[(local["bp_systolic"] < 120) & hypertension]

    truth = bool(viol.empty)

    if truth:
        expl = f"No individuals have a systolic blood pressure less than 120 mmHg and have a diagnosis of hypertension."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All individuals with a cholesterol level greater than 240 mg/dL have a diagnosis of either arthritis or asthma."""
    needed = ["cholesterol_mg_dl", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_or_asthma = diagnosis_norm.isin(["arthritis", "asthma"])

    applicable = local[local["cholesterol_mg_dl"] > 240]
    viol = local[(local["cholesterol_mg_dl"] > 240) & ~(arthritis_or_asthma)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one individual with a diagnosis of diabetes who has a BMI greater than 33."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")

    truth = bool((diabetes & (local["bmi"] > 33)).any())

    if truth:
        expl = f"Found at least one individual with diabetes who has a BMI greater than 33."
    else:
        expl = f"No individuals with diabetes who have a BMI greater than 33 found."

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
    main("./GPT-3-Tables/table_61.csv")
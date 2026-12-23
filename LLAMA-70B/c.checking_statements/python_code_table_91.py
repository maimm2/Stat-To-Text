import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = (local["bp_systolic"] >= 117) & (local["bp_systolic"] <= 154)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")

    truth = bool((diabetes & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of diabetes who is a smoker."
    else:
        expl = f"No individuals with a diagnosis of diabetes who are smokers found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    needed = ["diagnosis", "bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    mask = local["bp_diastolic"] >= 75

    applicable = local[hypertension]
    viol = local[hypertension & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    mask = local["age"] >= 33

    applicable = local[arthritis]
    viol = local[arthritis & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] > 200
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a cholesterol level greater than 200 mg/dL."
    else:
        expl = f"Most individuals do not have a cholesterol level greater than 200 mg/dL."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    mask = local["bmi"] < 20
    truth = bool(mask.empty)

    if truth:
        expl = f"No individuals have a BMI less than 20."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} individuals with a BMI less than 20. Individuals: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])

    mask = local["bmi"] > 30
    applicable = local[mask]
    viol = local[mask & ~(local["age"] >= 28)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")

    truth = bool((migraine & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of migraine who is a smoker."
    else:
        expl = f"No individuals with a diagnosis of migraine who are smokers found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    mask = local["bp_systolic"] >= 143

    applicable = local[asthma]
    viol = local[asthma & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    needed = ["smoker", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    mask = local["age"] <= 68

    applicable = local[smoker_yes]
    viol = local[smoker_yes & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    mask = local["bp_systolic"] >= 117

    applicable = local[hypertension]
    viol = local[hypertension & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    mask = local["bmi"] > 30

    truth = bool((diabetes & mask).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of diabetes who has a BMI greater than 30."
    else:
        expl = f"No individuals with a diagnosis of diabetes who have a BMI greater than 30 found."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] >= 75
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a diastolic blood pressure greater than or equal to 75 mmHg."
    else:
        expl = f"Most individuals do not have a diastolic blood pressure greater than or equal to 75 mmHg."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] <= 154
    truth = bool(mask.all())

    if truth:
        expl = f"No individuals have a systolic blood pressure greater than 154 mmHg."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} individuals with a systolic blood pressure greater than 154 mmHg. Individuals: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    mask = local["cholesterol_mg_dl"] >= 213

    applicable = local[arthritis]
    viol = local[arthritis & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    mask = local["age"] <= 68

    applicable = local[migraine]
    viol = local[migraine & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    needed = ["bmi", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bmi", "cholesterol_mg_dl"])

    mask = local["bmi"] > 30
    applicable = local[mask]
    viol = local[mask & ~(local["cholesterol_mg_dl"] >= 216)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")

    truth = bool((hypertension & ~smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of hypertension who is not a smoker."
    else:
        expl = f"No individuals with a diagnosis of hypertension who are not smokers found."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    mask = local["bmi"] <= 31.2

    applicable = local[asthma]
    viol = local[asthma & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] >= 127
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a systolic blood pressure greater than or equal to 127 mmHg."
    else:
        expl = f"Most individuals do not have a systolic blood pressure greater than or equal to 127 mmHg."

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
    main("./GPT-3-Tables/table_91.csv")
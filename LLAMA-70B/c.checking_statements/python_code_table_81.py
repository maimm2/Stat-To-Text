import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = (local["cholesterol_mg_dl"] >= 167) & (local["cholesterol_mg_dl"] <= 236)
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
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool((arthritis & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of arthritis who is a smoker."
    else:
        expl = f"No individuals with a diagnosis of arthritis who are smokers found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    mask = local["bp_systolic"] > 140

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
    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    mask = local["bmi"] > 20
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a BMI greater than 20."
    else:
        expl = f"Most individuals do not have a BMI greater than 20."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    mask = local["age"] > 70

    applicable = local[diabetes]
    viol = local[diabetes & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] >= 110
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    smoker_no = ~smoker_yes

    truth = bool((migraine & smoker_no).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of migraine who is not a smoker."
    else:
        expl = f"No individuals with a diagnosis of migraine who are not smokers found."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])

    mask = local["age"] < 65
    applicable = local[local["bmi"] < 25]
    viol = local[(local["bmi"] < 25) & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    mask = local["bp_systolic"] > 115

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
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] > 80
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a diastolic blood pressure greater than 80 mmHg."
    else:
        expl = f"Most individuals do not have a diastolic blood pressure greater than 80 mmHg."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    mask = local["bmi"] > 20

    applicable = local[arthritis]
    viol = local[arthritis & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool((hypertension & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of hypertension who is a smoker."
    else:
        expl = f"No individuals with a diagnosis of hypertension who are smokers found."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] >= 167
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    needed = ["bp_systolic", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bp_systolic", "age"])

    mask = local["age"] > 40
    applicable = local[local["bp_systolic"] > 140]
    viol = local[(local["bp_systolic"] > 140) & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    needed = ["diagnosis", "bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    mask = local["bp_diastolic"] < 90

    applicable = local[migraine]
    viol = local[migraine & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] > 120
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a systolic blood pressure greater than 120 mmHg."
    else:
        expl = f"Most individuals do not have a systolic blood pressure greater than 120 mmHg."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = local["bmi"] > 20

    applicable = local[smoker_yes]
    viol = local[smoker_yes & ~(mask)]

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
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    smoker_no = ~smoker_yes

    truth = bool((diabetes & smoker_no).any())

    if truth:
        expl = f"Found at least one individual with a diagnosis of diabetes who is not a smoker."
    else:
        expl = f"No individuals with a diagnosis of diabetes who are not smokers found."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])

    mask = local["age"] > 40
    applicable = local[local["bmi"] > 30]
    viol = local[(local["bmi"] > 30) & ~(mask)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = ~(local["bp_systolic"] > 150) | smoker_yes

    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_81.csv")
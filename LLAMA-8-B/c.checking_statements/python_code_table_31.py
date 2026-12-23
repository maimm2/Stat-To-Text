import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a diagnosis of either asthma, hypertension, arthritis, diabetes, or migraine."""

    needed = ["diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.isin(["asthma", "asthmatic"])
    hypertension = diagnosis_norm.isin(["hypertension", "hypertensive"])
    arthritis = diagnosis_norm.isin(["arthritis", "arthritic"])
    diabetes = diagnosis_norm.isin(["diabetes", "diabetic"])
    migraine = diagnosis_norm.isin(["migraine", "migraines"])

    viol = local[~(asthma | hypertension | arthritis | diabetes | migraine)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual in the table who is a smoker."""

    needed = ["smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[~smoker_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of asthma, their age is greater than 21."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.isin(["asthma", "asthmatic"])

    viol = local[asthma & (local["age"] <= 21)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} applicable rows."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most individuals in the table have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    viol = local[local["bp_systolic"] <= 120]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an individual has a diagnosis of hypertension, then their systolic blood pressure is greater than 140 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.isin(["hypertension", "hypertensive"])

    antecedent = hypertension
    consequent = local["bp_systolic"] > 140

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All individuals with a BMI greater than 30 have a diagnosis of either asthma or hypertension."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    bmi_high = local["bmi"] > 30
    asthma = local["diagnosis"].isin(["asthma", "asthmatic"])
    hypertension = local["diagnosis"].isin(["hypertension", "hypertensive"])

    viol = local[(bmi_high) & ~(asthma | hypertension)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bmi_high])} applicable rows."
    else:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one individual in the table who is not a smoker and has a diagnosis of asthma."""

    needed = ["smoker", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    smoker_no = local["smoker"].isin(["no", "n", "false", "f", "0"])
    asthma = local["diagnosis"].isin(["asthma", "asthmatic"])

    viol = local[smoker_no & asthma]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["smoker", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all individuals with a diagnosis of diabetes, their age is less than 50."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.isin(["diabetes", "diabetic"])

    viol = local[diabetes & (local["age"] >= 50)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes])} applicable rows."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most individuals in the table have a cholesterol level greater than 180 mg/dL."""

    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    viol = local[local["cholesterol_mg_dl"] <= 180]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an individual has a diagnosis of arthritis, then their BMI is less than 25."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    antecedent = local["diagnosis"].isin(["arthritis", "arthritic"])
    consequent = local["bmi"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All individuals with a systolic blood pressure greater than 150 mmHg have a diagnosis of either hypertension or asthma."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    bp_high = local["bp_systolic"] > 150
    hypertension = local["diagnosis"].isin(["hypertension", "hypertensive"])
    asthma = local["diagnosis"].isin(["asthma", "asthmatic"])

    viol = local[(bp_high) & ~(hypertension | asthma)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bp_high])} applicable rows."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one individual in the table who is a smoker and has a diagnosis of hypertension."""

    needed = ["smoker", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    hypertension = local["diagnosis"].isin(["hypertension", "hypertensive"])

    viol = local[smoker_yes & hypertension]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["smoker", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all individuals with a BMI between 20 and 25, their age is less than 40."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    bmi_mid = (local["bmi"] >= 20) & (local["bmi"] <= 25)
    viol = local[bmi_mid & (local["age"] >= 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bmi_mid])} applicable rows."
    else:
        preview = viol[["bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most individuals in the table have a diastolic blood pressure greater than 70 mmHg."""

    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    viol = local[local["bp_diastolic"] <= 70]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["bp_diastolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If an individual has a diagnosis of asthma, then their BMI is less than 30."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    antecedent = local["diagnosis"].isin(["asthma", "asthmatic"])
    consequent = local["bmi"] < 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All individuals with a cholesterol level greater than 200 mg/dL have a diagnosis of either hypertension or diabetes."""

    needed = ["cholesterol_mg_dl", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    cholesterol_high = local["cholesterol_mg_dl"] > 200
    hypertension = local["diagnosis"].isin(["hypertension", "hypertensive"])
    diabetes = local["diagnosis"].isin(["diabetes", "diabetic"])

    viol = local[(cholesterol_high) & ~(hypertension | diabetes)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[cholesterol_high])} applicable rows."
    else:
        preview = viol[["cholesterol_mg_dl", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one individual in the table who is not a smoker and has a diagnosis of hypertension."""

    needed = ["smoker", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    smoker_no = local["smoker"].isin(["no", "n", "false", "f", "0"])
    hypertension = local["diagnosis"].isin(["hypertension", "hypertensive"])

    viol = local[smoker_no & hypertension]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["smoker", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all individuals with a systolic blood pressure less than 120 mmHg, their age is less than 40."""

    needed = ["bp_systolic", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    bp_low = (local["bp_systolic"] < 120)
    viol = local[bp_low & (local["age"] >= 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bp_low])} applicable rows."
    else:
        preview = viol[["bp_systolic", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most individuals in the table have a BMI greater than 20."""

    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    viol = local[local["bmi"] <= 20]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If an individual has a diagnosis of diabetes, then their age is less than 40."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()

    antecedent = local["diagnosis"].isin(["diabetes", "diabetic"])
    consequent = local["age"] < 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_31.csv")
import pandas as pd
import sys

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals with diabetes have a systolic blood pressure greater than 110 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    antecedent = diabetes_yes
    consequent = local["bp_systolic"] > 110

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with asthma who is a smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    antecedent = asthma_yes
    consequent = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with hypertension, their age is greater than 40 years."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    antecedent = hypertension_yes
    consequent = local["age"] > 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most individuals in the table have a BMI less than 32."""

    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    consequent = local["bmi"] < 32

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No individuals with arthritis are smokers."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    antecedent = arthritis_yes
    consequent = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If an individual has a BMI greater than 30, then their cholesterol level is greater than 200 mg/dl."""

    needed = ["bmi", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bmi", "cholesterol_mg_dl"])

    antecedent = local["bmi"] > 30
    consequent = local["cholesterol_mg_dl"] > 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bmi", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All individuals with a systolic blood pressure greater than 140 mmHg have a diagnosis of hypertension."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    antecedent = local["bp_systolic"] > 140
    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    consequent = hypertension_yes

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one individual with a diagnosis of migraine who is a smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    migraine_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine_yes = migraine_norm.isin(["migraine", "yes", "y", "true", "t", "1"])

    antecedent = migraine_yes
    consequent = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all individuals with a BMI between 25 and 30, their age is less than 60 years."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    antecedent = local["bmi"].between(25, 30, inclusive="both")
    consequent = local["age"] < 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most individuals in the table have a systolic blood pressure less than 150 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    consequent = local["bp_systolic"] < 150

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If an individual is a smoker, then their age is less than 60 years."""

    needed = ["smoker", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    antecedent = smoker_yes
    consequent = local["age"] < 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "smoker", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All individuals with a diagnosis of asthma have a BMI less than 32."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    antecedent = asthma_yes
    consequent = local["bmi"] < 32

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one individual with a systolic blood pressure greater than 160 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    antecedent = local["bp_systolic"] > 160

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all individuals with a diagnosis of diabetes, their cholesterol level is greater than 200 mg/dl."""

    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    antecedent = diabetes_yes
    consequent = local["cholesterol_mg_dl"] > 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most individuals in the table have a diagnosis of asthma or diabetes."""

    needed = ["diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])
    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    consequent = asthma_yes | diabetes_yes

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If an individual has a BMI greater than 30, then their age is greater than 40 years."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    antecedent = local["bmi"] > 30
    consequent = local["age"] > 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All individuals with a systolic blood pressure less than 120 mmHg have a diagnosis of arthritis."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    antecedent = local["bp_systolic"] < 120
    consequent = arthritis_yes

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one individual with a diagnosis of hypertension who is a non-smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_no = ~smoker_norm.isin(["yes", "y", "true", "t", "1"])

    antecedent = hypertension_yes & smoker_no

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all individuals with a BMI less than 25, their age is less than 50 years."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    antecedent = local["bmi"] < 25
    consequent = local["age"] < 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most individuals in the table have a systolic blood pressure between 120 and 140 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    consequent = local["bp_systolic"].between(120, 140, inclusive="both")

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["patient_id", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_21.csv")
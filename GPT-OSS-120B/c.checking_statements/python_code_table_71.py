import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_smoker(series):
    true_vals = {"yes", "y", "true", "1", True, 1}
    return series.astype(str).str.lower().isin(true_vals)

def stmt_1(df):
    """1. All patients with diagnosis asthma have systolic blood pressure between 113 and 149."""
    subset = df[df["diagnosis"] == "asthma"]
    condition = subset["bp_systolic"].between(113, 149, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients satisfy the range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} asthma patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. There exists at least one patient with cholesterol above 240 mg/dL."""
    condition = df["cholesterol_mg_dl"] > 240
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with cholesterol >240."
    else:
        expl = "No patient has cholesterol >240."
    return truth, expl

def stmt_3(df):
    """3. Most patients (more than half) are smokers."""
    total = len(df)
    smokers = df["is_smoker"].sum()
    truth = smokers > total / 2
    expl = f"{smokers}/{total} patients are smokers ({smokers/total:.1%})."
    return truth, expl

def stmt_4(df):
    """4. No patient with diagnosis diabetes has a BMI below 22."""
    subset = df[df["diagnosis"] == "diabetes"]
    condition = subset["bmi"] >= 22
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetes patients have BMI >=22."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} diabetes patients have BMI <22 (values: {viol['bmi'].tolist()})."
    return truth, expl

def stmt_5(df):
    """5. If a patient is older than 60, then their systolic blood pressure is at least 143."""
    subset = df[df["age"] > 60]
    condition = subset["bp_systolic"] >= 143
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients >60 have systolic >=143."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients >60 violate (systolic: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_6(df):
    """6. All patients with cholesterol between 170 and 180 have a diastolic pressure of at least 85."""
    subset = df[df["cholesterol_mg_dl"].between(170, 180, inclusive="both")]
    condition = subset["bp_diastolic"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients in cholesterol range satisfy diastolic >=85."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diastolic: {viol['bp_diastolic'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. There exists at least one patient with BMI over 34."""
    condition = df["bmi"] > 34
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with BMI >34."
    else:
        expl = "No patient has BMI >34."
    return truth, expl

def stmt_8(df):
    """8. The majority of patients have cholesterol above 200 mg/dL."""
    total = len(df)
    count = (df["cholesterol_mg_dl"] > 200).sum()
    truth = count > total / 2
    expl = f"{count}/{total} patients have cholesterol >200 ({count/total:.1%})."
    return truth, expl

def stmt_9(df):
    """9. If a patient is a smoker, then their age is at least 27."""
    subset = df[df["is_smoker"]]
    condition = subset["age"] >= 27
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} smokers are aged >=27."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} smokers are younger than 27 (ages: {viol['age'].tolist()})."
    return truth, expl

def stmt_10(df):
    """10. No patient with diagnosis hypertension has a cholesterol below 170."""
    subset = df[df["diagnosis"] == "hypertension"]
    condition = subset["cholesterol_mg_dl"] >= 170
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have cholesterol >=170."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients have cholesterol <170 (values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_11(df):
    """11. All patients with BMI between 22 and 23 have cholesterol between 170 and 210."""
    subset = df[df["bmi"].between(22, 23, inclusive="both")]
    condition = subset["cholesterol_mg_dl"].between(170, 210, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI 22-23 satisfy cholesterol range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_12(df):
    """12. There exists at least one patient whose diastolic pressure is exactly 70."""
    condition = df["bp_diastolic"] == 70
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with diastolic = 70."
    else:
        expl = "No patient has diastolic = 70."
    return truth, expl

def stmt_13(df):
    """13. More than half of the patients have systolic blood pressure of 120 or higher."""
    total = len(df)
    count = (df["bp_systolic"] >= 120).sum()
    truth = count > total / 2
    expl = f"{count}/{total} patients have systolic >=120 ({count/total:.1%})."
    return truth, expl

def stmt_14(df):
    """14. If a patient’s cholesterol is above 240, then they are a smoker."""
    subset = df[df["cholesterol_mg_dl"] > 240]
    condition = subset["is_smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol >240 are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients with cholesterol >240 are non‑smokers (ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_15(df):
    """15. No patient with diagnosis asthma has a diastolic pressure below 70."""
    subset = df[df["diagnosis"] == "asthma"]
    condition = subset["bp_diastolic"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients have diastolic >=70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} asthma patients have diastolic <70 (values: {viol['bp_diastolic'].tolist()})."
    return truth, expl

def stmt_16(df):
    """16. All patients with diagnosis migraine have a BMI below 28."""
    subset = df[df["diagnosis"] == "migraine"]
    condition = subset["bmi"] < 28
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients have BMI <28."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} migraine patients have BMI >=28 (values: {viol['bmi'].tolist()})."
    return truth, expl

def stmt_17(df):
    """17. There exists at least one patient with both systolic and diastolic blood pressure equal to 151 and 91 respectively."""
    condition = (df["bp_systolic"] == 151) & (df["bp_diastolic"] == 91)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with systolic=151 and diastolic=91."
    else:
        expl = "No patient matches the specified BP values."
    return truth, expl

def stmt_18(df):
    """18. The majority of patients have a BMI of 27 or higher."""
    total = len(df)
    count = (df["bmi"] >= 27).sum()
    truth = count > total / 2
    expl = f"{count}/{total} patients have BMI >=27 ({count/total:.1%})."
    return truth, expl

def stmt_19(df):
    """19. If a patient is older than 70, then they have asthma."""
    subset = df[df["age"] > 70]
    condition = subset["diagnosis"] == "asthma"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients >70 have asthma."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients >70 do not have asthma (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_20(df):
    """20. All patients with diagnosis hypertension have diastolic pressure of at least 90."""
    subset = df[df["diagnosis"] == "hypertension"]
    condition = subset["bp_diastolic"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have diastolic >=90."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients have diastolic <90 (values: {viol['bp_diastolic'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_71.csv")
    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Normalize smoker column to boolean
    if "smoker" in df.columns:
        df["is_smoker"] = normalize_smoker(df["smoker"])
    else:
        df["is_smoker"] = False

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
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
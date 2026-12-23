import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_smoker(series: pd.Series) -> pd.Series:
    """Convert various string/int representations to boolean."""
    return series.astype(str).str.lower().isin(["yes", "y", "true", "1", "t"])

def stmt_1(df: pd.DataFrame):
    """1. All hypertension patients have systolic blood pressure between 116 and 135 mmHg."""
    subset = df[df["diagnosis"] == "hypertension"]
    if subset.empty:
        return True, "No hypertension patients in data; condition vacuously true."
    condition = subset["bp_systolic"].between(116, 135, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} hypertension patients have systolic 116‑135."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (systolic values: {viol['bp_systolic'].tolist()})."

def stmt_2(df: pd.DataFrame):
    """2. No diabetic patient is a smoker."""
    subset = df[df["diagnosis"] == "diabetic"]
    if subset.empty:
        return True, "No diabetic patients; condition vacuously true."
    smokers = subset[subset["smoker"]]
    truth = smokers.empty
    if truth:
        return True, "No diabetic patient is marked as smoker."
    return False, f"{len(smokers)} diabetic patients are smokers (ids: {smokers['patient_id'].tolist()})."

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one patient with cholesterol above 240 mg/dL."""
    exists = (df["cholesterol_mg_dl"] > 240).any()
    if exists:
        pid = df.loc[df["cholesterol_mg_dl"] > 240, "patient_id"].iloc[0]
        return True, f"Patient {pid} has cholesterol >240."
    return False, "No patient exceeds cholesterol 240."

def stmt_4(df: pd.DataFrame):
    """4. Most patients have a BMI greater than 25."""
    total = len(df)
    count = (df["bmi"] > 25).sum()
    truth = count > total / 2
    return truth, f"{count}/{total} patients have BMI >25 ({count/total:.1%})."

def stmt_5(df: pd.DataFrame):
    """5. All patients with BMI over 33 have cholesterol of at least 180 mg/dL."""
    subset = df[df["bmi"] > 33]
    if subset.empty:
        return True, "No patients with BMI >33; condition vacuously true."
    condition = subset["cholesterol_mg_dl"] >= 180
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} patients satisfy cholesterol ≥180."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."

def stmt_6(df: pd.DataFrame):
    """6. No patient with systolic blood pressure below 120 mmHg has diastolic blood pressure above 90 mmHg."""
    subset = df[df["bp_systolic"] < 120]
    if subset.empty:
        return True, "No patient with systolic <120; condition vacuously true."
    condition = subset["bp_diastolic"] <= 90
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} low‑systolic patients have diastolic ≤90."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (diastolic: {viol['bp_diastolic'].tolist()})."

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one patient with both systolic blood pressure above 150 mmHg and diastolic blood pressure above 90 mmHg."""
    cond = (df["bp_systolic"] > 150) & (df["bp_diastolic"] > 90)
    exists = cond.any()
    if exists:
        pid = df.loc[cond, "patient_id"].iloc[0]
        return True, f"Patient {pid} meets both criteria."
    return False, "No patient meets both high systolic and diastolic thresholds."

def stmt_8(df: pd.DataFrame):
    """8. All asthma patients have cholesterol of at least 218 mg/dL."""
    subset = df[df["diagnosis"] == "asthma"]
    if subset.empty:
        return True, "No asthma patients; condition vacuously true."
    condition = subset["cholesterol_mg_dl"] >= 218
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} asthma patients have cholesterol ≥218."
    viol = subset[~condition]
    return False, f"{len(viol)} asthma patients violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."

def stmt_9(df: pd.DataFrame):
    """9. No migraine patient has a BMI below 24."""
    subset = df[df["diagnosis"] == "migraine"]
    if subset.empty:
        return True, "No migraine patients; condition vacuously true."
    condition = subset["bmi"] >= 24
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} migraine patients have BMI ≥24."
    viol = subset[~condition]
    return False, f"{len(viol)} migraine patients violate (BMI: {viol['bmi'].tolist()})."

def stmt_10(df: pd.DataFrame):
    """10. Most patients are non-smokers."""
    total = len(df)
    non_smokers = (~df["smoker"]).sum()
    truth = non_smokers > total / 2
    return truth, f"{non_smokers}/{total} patients are non‑smokers ({non_smokers/total:.1%})."

def stmt_11(df: pd.DataFrame):
    """11. If a patient is a smoker, then their cholesterol is at least 215 mg/dL."""
    smokers = df[df["smoker"]]
    if smokers.empty:
        return True, "No smokers in data; condition vacuously true."
    condition = smokers["cholesterol_mg_dl"] >= 215
    truth = condition.all()
    if truth:
        return True, f"All {len(smokers)} smokers have cholesterol ≥215."
    viol = smokers[~condition]
    return False, f"{len(viol)} smokers violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."

def stmt_12(df: pd.DataFrame):
    """12. If a patient is aged 60 or older, then their diastolic blood pressure is at least 76 mmHg."""
    older = df[df["age"] >= 60]
    if older.empty:
        return True, "No patients aged ≥60; condition vacuously true."
    condition = older["bp_diastolic"] >= 76
    truth = condition.all()
    if truth:
        return True, f"All {len(older)} older patients have diastolic ≥76."
    viol = older[~condition]
    return False, f"{len(viol)} older patients violate (diastolic: {viol['bp_diastolic'].tolist()})."

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one patient with BMI between 20 and 21."""
    cond = df["bmi"].between(20, 21, inclusive="both")
    exists = cond.any()
    if exists:
        pid = df.loc[cond, "patient_id"].iloc[0]
        return True, f"Patient {pid} has BMI within 20‑21."
    return False, "No patient has BMI between 20 and 21."

def stmt_14(df: pd.DataFrame):
    """14. All hypertension patients have diastolic blood pressure between 74 and 98 mmHg."""
    subset = df[df["diagnosis"] == "hypertension"]
    if subset.empty:
        return True, "No hypertension patients; condition vacuously true."
    condition = subset["bp_diastolic"].between(74, 98, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} hypertension patients have diastolic 74‑98."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (diastolic: {viol['bp_diastolic'].tolist()})."

def stmt_15(df: pd.DataFrame):
    """15. Most patients have cholesterol above 200 mg/dL."""
    total = len(df)
    count = (df["cholesterol_mg_dl"] > 200).sum()
    truth = count > total / 2
    return truth, f"{count}/{total} patients have cholesterol >200 ({count/total:.1%})."

def stmt_16(df: pd.DataFrame):
    """16. No patient with BMI under 22 has cholesterol below 200 mg/dL."""
    subset = df[df["bmi"] < 22]
    if subset.empty:
        return True, "No patients with BMI <22; condition vacuously true."
    condition = subset["cholesterol_mg_dl"] >= 200
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} low‑BMI patients have cholesterol ≥200."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."

def stmt_17(df: pd.DataFrame):
    """17. If diagnosis is arthritis, then systolic blood pressure is at least 117 mmHg."""
    subset = df[df["diagnosis"] == "arthritis"]
    if subset.empty:
        return True, "No arthritis patients; condition vacuously true."
    condition = subset["bp_systolic"] >= 117
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} arthritis patients have systolic ≥117."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (systolic: {viol['bp_systolic'].tolist()})."

def stmt_18(df: pd.DataFrame):
    """18. All patients with diastolic blood pressure of 95 mmHg or higher have cholesterol above 200 mg/dL."""
    subset = df[df["bp_diastolic"] >= 95]
    if subset.empty:
        return True, "No patients with diastolic ≥95; condition vacuously true."
    condition = subset["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} high‑diastolic patients have cholesterol >200."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (cholesterol: {viol['cholesterol_mg_dl'].tolist()})."

def stmt_19(df: pd.DataFrame):
    """19. No patient with cholesterol below 180 mg/dL is a smoker."""
    subset = df[df["cholesterol_mg_dl"] < 180]
    if subset.empty:
        return True, "No patients with cholesterol <180; condition vacuously true."
    smokers = subset[subset["smoker"]]
    truth = smokers.empty
    if truth:
        return True, "No low‑cholesterol patient is a smoker."
    return False, f"{len(smokers)} low‑cholesterol patients are smokers (ids: {smokers['patient_id'].tolist()})."

def stmt_20(df: pd.DataFrame):
    """20. All patients aged under 30 have systolic blood pressure of at most 155 mmHg."""
    subset = df[df["age"] < 30]
    if subset.empty:
        return True, "No patients under 30; condition vacuously true."
    condition = subset["bp_systolic"] <= 155
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} young patients have systolic ≤155."
    viol = subset[~condition]
    return False, f"{len(viol)} patients violate (systolic: {viol['bp_systolic'].tolist()})."

def main():
    df = pd.read_csv("./GPT-3-Tables/table_11.csv")

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize diagnosis strings
    if "diagnosis" in df.columns:
        df["diagnosis"] = df["diagnosis"].astype(str).str.lower()

    # Standardize smoker to boolean
    if "smoker" in df.columns:
        df["smoker"] = normalize_smoker(df["smoker"])

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
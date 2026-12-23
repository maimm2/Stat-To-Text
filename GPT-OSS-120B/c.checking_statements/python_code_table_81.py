import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_smoker(series: pd.Series) -> pd.Series:
    """Convert various truthy strings to boolean."""
    return series.astype(str).str.lower().isin(["yes", "true", "1", "y", "t"])

def stmt_1(df: pd.DataFrame):
    """1. For all arthritis patients, systolic blood pressure is between 114 and 124 mmHg."""
    arthritis = df[df["diagnosis"] == "arthritis"]
    condition = arthritis["bp_systolic"].between(114, 124, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(arthritis)} arthritis patients have systolic BP in [114,124]."
    else:
        viol = arthritis[~condition]
        expl = f"{len(viol)} arthritis patients violate (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with cholesterol above 230 mg/dL."""
    condition = df["cholesterol_mg_dl"] > 230
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with cholesterol > 230."
    else:
        expl = "No patient has cholesterol > 230."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients in the table are smokers."""
    smokers = df["smoker"].sum()
    total = len(df)
    truth = smokers > total / 2
    expl = f"{smokers}/{total} patients are smokers ({smokers/total:.1%})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No diabetes patient has a diastolic blood pressure greater than 84 mmHg."""
    diabetes = df[df["diagnosis"] == "diabetes"]
    condition = diabetes["bp_diastolic"] <= 84
    truth = condition.all()
    if truth:
        expl = f"All {len(diabetes)} diabetes patients have diastolic BP ≤ 84."
    else:
        viol = diabetes[~condition]
        expl = f"{len(viol)} diabetes patients violate (values: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a patient is a smoker, then their cholesterol is at least 167 mg/dL."""
    smokers = df[df["smoker"]]
    condition = smokers["cholesterol_mg_dl"] >= 167
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol ≥ 167."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. For all patients aged 22, the diagnosis is migraine."""
    age22 = df[df["age"] == 22]
    condition = age22["diagnosis"] == "migraine"
    truth = condition.all()
    if truth:
        expl = f"All {len(age22)} patients aged 22 are diagnosed with migraine."
    else:
        viol = age22[~condition]
        expl = f"{len(viol)} patients aged 22 have other diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one migraine patient with a systolic blood pressure of 150 mmHg."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["bp_systolic"] == 150
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} migraine patient(s) with systolic BP = 150."
    else:
        expl = "No migraine patient has systolic BP = 150."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hypertension patients have a systolic blood pressure above 140 mmHg."""
    hyper = df[df["diagnosis"] == "hypertension"]
    condition = hyper["bp_systolic"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(hyper)} hypertension patients have systolic BP > 140."
    else:
        viol = hyper[~condition]
        expl = f"{len(viol)} hypertension patients violate (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No smoker has a BMI less than 21."""
    smokers = df[df["smoker"]]
    condition = smokers["bmi"] >= 21
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI ≥ 21."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a patient is diagnosed with asthma, then their cholesterol is below 200 mg/dL."""
    asthma = df[df["diagnosis"] == "asthma"]
    condition = asthma["cholesterol_mg_dl"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients have cholesterol < 200."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients violate (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All patients older than 70 have a diagnosis of diabetes."""
    older70 = df[df["age"] > 70]
    condition = older70["diagnosis"] == "diabetes"
    truth = condition.all()
    if truth:
        expl = f"All {len(older70)} patients >70 are diagnosed with diabetes."
    else:
        viol = older70[~condition]
        expl = f"{len(viol)} patients >70 have other diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one patient with a BMI over 30 who is not a smoker."""
    condition = (df["bmi"] > 30) & (~df["smoker"])
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} patient(s) with BMI > 30 and not smokers."
    else:
        expl = "No patient meets BMI > 30 and non‑smoker criteria."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All migraine patients have a systolic blood pressure of at least 114 mmHg."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["bp_systolic"] >= 114
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have systolic BP ≥ 114."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All patients with a cholesterol level of 167 mg/dL have a diagnosis of hypertension or migraine."""
    chol167 = df[df["cholesterol_mg_dl"] == 167]
    condition = chol167["diagnosis"].isin(["hypertension", "migraine"])
    truth = condition.all()
    if truth:
        expl = f"All {len(chol167)} patients with cholesterol 167 have correct diagnoses."
    else:
        viol = chol167[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a patient’s BMI is between 24 and 26, then they are a smoker."""
    bmi_range = df[df["bmi"].between(24, 26, inclusive="both")]
    condition = bmi_range["smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(bmi_range)} patients with BMI 24‑26 are smokers."
    else:
        viol = bmi_range[~condition]
        expl = f"{len(viol)} patients violate (BMI values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All patients with a diastolic blood pressure of 85 mmHg have a diagnosis of asthma or migraine."""
    dbp85 = df[df["bp_diastolic"] == 85]
    condition = dbp85["diagnosis"].isin(["asthma", "migraine"])
    truth = condition.all()
    if truth:
        expl = f"All {len(dbp85)} patients with diastolic BP 85 have correct diagnoses."
    else:
        viol = dbp85[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No patient with a systolic blood pressure of 114 mmHg has a diagnosis of diabetes."""
    sbp114 = df[df["bp_systolic"] == 114]
    condition = ~sbp114["diagnosis"].isin(["diabetes"])
    truth = condition.all()
    if truth:
        expl = f"All {len(sbp114)} patients with systolic BP 114 are not diabetic."
    else:
        viol = sbp114[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients with cholesterol above 230 mg/dL have a diagnosis of arthritis or migraine."""
    chol_gt230 = df[df["cholesterol_mg_dl"] > 230]
    condition = chol_gt230["diagnosis"].isin(["arthritis", "migraine"])
    truth = condition.all()
    if truth:
        expl = f"All {len(chol_gt230)} high‑cholesterol patients have correct diagnoses."
    else:
        viol = chol_gt230[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a patient is older than 60, then their systolic blood pressure is at least 117 mmHg."""
    older60 = df[df["age"] > 60]
    condition = older60["bp_systolic"] >= 117
    truth = condition.all()
    if truth:
        expl = f"All {len(older60)} patients >60 have systolic BP ≥ 117."
    else:
        viol = older60[~condition]
        expl = f"{len(viol)} patients violate (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with a BMI under 23 have a diagnosis of arthritis or migraine."""
    bmi_under23 = df[df["bmi"] < 23]
    condition = bmi_under23["diagnosis"].isin(["arthritis", "migraine"])
    truth = condition.all()
    if truth:
        expl = f"All {len(bmi_under23)} patients with BMI <23 have correct diagnoses."
    else:
        viol = bmi_under23[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_81.csv")

    # Convert numeric columns safely.
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize smoker column to boolean.
    if "smoker" in df.columns:
        df["smoker"] = normalize_smoker(df["smoker"])
    else:
        df["smoker"] = False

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
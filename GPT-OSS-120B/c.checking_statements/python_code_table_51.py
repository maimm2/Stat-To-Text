import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_diag(s):
    if pd.isna(s):
        return ""
    return str(s).strip().lower()

def is_smoker(val):
    if isinstance(val, bool):
        return val
    if pd.isna(val):
        return False
    s = str(val).strip().lower()
    return s in {"yes", "y", "true", "1", "smoker"}

def stmt_1(df):
    """1. For all individuals diagnosed with hypertension, systolic blood pressure is at least 127 mmHg."""
    subset = df[df["diagnosis_norm"] == "hypertension"]
    condition = subset["bp_systolic"] >= 127
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have systolic >=127."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. For all individuals with asthma, systolic blood pressure is at least 119 mmHg."""
    subset = df[df["diagnosis_norm"] == "asthma"]
    condition = subset["bp_systolic"] >= 119
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients have systolic >=119."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} asthma patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_3(df):
    """3. If a patient is a smoker, then their cholesterol level is at least 170 mg/dL."""
    smokers = df[df["smoker_bool"]]
    condition = smokers["cholesterol_mg_dl"] >= 170
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol >=170."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_4(df):
    """4. If a patient has a diastolic blood pressure of 87 mmHg, then their diagnosis is either hypertension, diabetes, or migraine."""
    subset = df[df["bp_diastolic"] == 87]
    allowed = {"hypertension", "diabetes", "migraine"}
    condition = subset["diagnosis_norm"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with diastolic 87 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_5(df):
    """5. All patients with BMI between 20 and 25 inclusive are smokers."""
    subset = df[df["bmi"].between(20, 25, inclusive="both")]
    condition = subset["smoker_bool"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI 20‑25 are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (patient_ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_6(df):
    """6. All patients with BMI over 31 have a diagnosis of either hypertension or migraine."""
    subset = df[df["bmi"] > 31]
    allowed = {"hypertension", "migraine"}
    condition = subset["diagnosis_norm"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI>31 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. If a patient is diagnosed with diabetes, then their age is between 22 and 57 years inclusive."""
    subset = df[df["diagnosis_norm"] == "diabetes"]
    condition = subset["age"].between(22, 57, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetes patients are aged 22‑57."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (ages: {viol['age'].tolist()})."
    return truth, expl

def stmt_8(df):
    """8. No patient with a migraine diagnosis is a smoker."""
    subset = df[df["diagnosis_norm"] == "migraine"]
    condition = ~subset["smoker_bool"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients are non‑smokers."
    else:
        viol = subset[subset["smoker_bool"]]
        expl = f"{len(viol)} migraine patients are smokers (patient_ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_9(df):
    """9. There exists at least one patient with both systolic BP above 150 mmHg and diastolic BP above 90 mmHg."""
    condition = (df["bp_systolic"] > 150) & (df["bp_diastolic"] > 90)
    truth = condition.any()
    if truth:
        expl = f"At least one patient satisfies the condition (example patient_id: {df[condition].iloc[0]['patient_id']})."
    else:
        expl = "No patient has systolic >150 and diastolic >90."
    return truth, expl

def stmt_10(df):
    """10. There exists at least one non‑smoker whose cholesterol level is below 200 mg/dL."""
    condition = (~df["smoker_bool"]) & (df["cholesterol_mg_dl"] < 200)
    truth = condition.any()
    if truth:
        expl = f"Patient {df[condition].iloc[0]['patient_id']} is a non‑smoker with cholesterol <200."
    else:
        expl = "No non‑smoker has cholesterol <200."
    return truth, expl

def stmt_11(df):
    """11. There exists at least one patient whose cholesterol level is exactly 210 mg/dL."""
    condition = df["cholesterol_mg_dl"] == 210
    truth = condition.any()
    if truth:
        expl = f"Patient {df[condition].iloc[0]['patient_id']} has cholesterol exactly 210."
    else:
        expl = "No patient has cholesterol exactly 210."
    return truth, expl

def stmt_12(df):
    """12. Most patients (more than half) have cholesterol levels above 200 mg/dL."""
    count_above = (df["cholesterol_mg_dl"] > 200).sum()
    total = len(df)
    truth = count_above > total / 2
    expl = f"{count_above} out of {total} patients have cholesterol >200."
    return truth, expl

def stmt_13(df):
    """13. All patients with cholesterol above 240 mg/dL have a diagnosis of either asthma or arthritis."""
    subset = df[df["cholesterol_mg_dl"] > 240]
    allowed = {"asthma", "arthritis"}
    condition = subset["diagnosis_norm"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑cholesterol patients have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_14(df):
    """14. No patient with arthritis is a non‑smoker."""
    subset = df[df["diagnosis_norm"] == "arthritis"]
    condition = subset["smoker_bool"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} arthritis patients are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} arthritis patients are non‑smokers (patient_ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_15(df):
    """15. If a patient’s age is over 70, then they have either asthma, hypertension, or arthritis."""
    subset = df[df["age"] > 70]
    allowed = {"asthma", "hypertension", "arthritis"}
    condition = subset["diagnosis_norm"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients over 70 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients over 70 violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_16(df):
    """16. All patients aged 70 or older have a systolic blood pressure of at least 127 mmHg."""
    subset = df[df["age"] >= 70]
    condition = subset["bp_systolic"] >= 127
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients >=70 have systolic >=127."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_17(df):
    """17. Patients with cholesterol between 190 and 210 mg/dL are diagnosed with either diabetes, hypertension, migraine, or asthma."""
    subset = df[df["cholesterol_mg_dl"].between(190, 210, inclusive="both")]
    allowed = {"diabetes", "hypertension", "migraine", "asthma"}
    condition = subset["diagnosis_norm"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients in cholesterol range have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_18(df):
    """18. Every patient with diastolic blood pressure of 82 mmHg is either a smoker or has diabetes."""
    subset = df[df["bp_diastolic"] == 82]
    condition = subset["smoker_bool"] | (subset["diagnosis_norm"] == "diabetes")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with diastolic 82 satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (patient_ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_19(df):
    """19. All patients whose BMI is greater than 30 have cholesterol of at least 170 mg/dL."""
    subset = df[df["bmi"] > 30]
    condition = subset["cholesterol_mg_dl"] >= 170
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI>30 have cholesterol >=170."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_20(df):
    """20. If a patient’s systolic blood pressure is exactly 152 mmHg, then their diagnosis is asthma."""
    subset = df[df["bp_systolic"] == 152]
    condition = subset["diagnosis_norm"] == "asthma"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with systolic 152 have asthma."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_51.csv")

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalized diagnosis
    df["diagnosis_norm"] = df["diagnosis"].apply(normalize_diag)

    # Smoker boolean
    df["smoker_bool"] = df["smoker"].apply(is_smoker)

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
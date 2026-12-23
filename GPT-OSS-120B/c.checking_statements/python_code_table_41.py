import pandas as pd
import re

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def _prepare_df(df: pd.DataFrame) -> pd.DataFrame:
    # Convert numeric columns
    for col in ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Parse diagnoses into a set for easier lookup
    def parse_diag(x):
        if pd.isna(x):
            return set()
        parts = re.split(r"[;,]", str(x))
        return set(p.strip().lower() for p in parts if p.strip())
    df["diagnoses_set"] = df["diagnosis"].apply(parse_diag)
    # Normalise smoker column to boolean
    df["smoker_bool"] = df["smoker"].astype(str).str.lower().isin({"yes", "true", "1", "y"})
    return df

def stmt_1(df: pd.DataFrame):
    """All migraine patients have systolic blood pressure between 112 and 156 mmHg."""
    migraine = df[df["diagnoses_set"].apply(lambda s: "migraine" in s)]
    condition = migraine["bp_systolic"].between(112, 156, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(migraine)} migraine patients satisfy the range."
    else:
        viol = migraine[~condition]
        expl = f"{len(viol)} migraine patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """There exists at least one patient with a BMI less than 21."""
    condition = df["bmi"] < 21
    truth = condition.any()
    if truth:
        viol = df[condition]
        expl = f"Patients with BMI <21 (IDs: {', '.join(map(str, viol['patient_id']))})."
    else:
        expl = "No patient has BMI <21."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """Most patients are non-smokers."""
    non_smokers = df[~df["smoker_bool"]]
    truth = len(non_smokers) > len(df) / 2
    expl = f"{len(non_smokers)} non-smokers vs {len(df) - len(non_smokers)} smokers."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """No asthma patient has cholesterol above 220 mg/dL."""
    asthma = df[df["diagnoses_set"].apply(lambda s: "asthma" in s)]
    condition = asthma["cholesterol_mg_dl"] <= 220
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients have cholesterol ≤220."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients exceed 220 (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """If a patient is diagnosed with hypertension, then their diastolic blood pressure is at most 89 mmHg."""
    hyper = df[df["diagnoses_set"].apply(lambda s: "hypertension" in s)]
    condition = hyper["bp_diastolic"] <= 89
    truth = condition.all()
    if truth:
        expl = f"All {len(hyper)} hypertension patients have diastolic ≤89."
    else:
        viol = hyper[~condition]
        expl = f"{len(viol)} hypertension patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """The patient with the highest BMI (34.0) is diagnosed with migraine."""
    max_bmi = df["bmi"].max()
    top = df[df["bmi"] == max_bmi]
    truth = (max_bmi == 34.0) and top["diagnoses_set"].apply(lambda s: "migraine" in s).all()
    if truth:
        expl = f"Highest BMI is 34.0 and patient(s) {', '.join(map(str, top['patient_id']))} have migraine."
    else:
        expl = f"Highest BMI is {max_bmi}. Condition not met."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """There are two patients with a systolic blood pressure of 146 mmHg."""
    cnt = (df["bp_systolic"] == 146).sum()
    truth = cnt == 2
    expl = f"Found {cnt} patient(s) with systolic 146."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """All patients aged 70 or older have diastolic blood pressure of at least 86 mmHg."""
    older = df[df["age"] >= 70]
    condition = older["bp_diastolic"] >= 86
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} patients ≥70 satisfy diastolic ≥86."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} patients ≥70 violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """No smoker has cholesterol below 170 mg/dL."""
    smokers = df[df["smoker_bool"]]
    condition = smokers["cholesterol_mg_dl"] >= 170
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol ≥170."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """If a patient has cholesterol above 240 mg/dL, then they are diagnosed with hypertension."""
    high_chol = df[df["cholesterol_mg_dl"] > 240]
    condition = high_chol["diagnoses_set"].apply(lambda s: "hypertension" in s)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_chol)} high‑cholesterol patients have hypertension."
    else:
        viol = high_chol[~condition]
        expl = f"{len(viol)} patients >240 lack hypertension (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """All patients with BMI between 31 and 32 inclusive are diagnosed with hypertension, diabetes, or arthritis."""
    bmi_grp = df[df["bmi"].between(31, 32, inclusive="both")]
    condition = bmi_grp["diagnoses_set"].apply(lambda s: any(d in s for d in ["hypertension", "diabetes", "arthritis"]))
    truth = condition.all()
    if truth:
        expl = f"All {len(bmi_grp)} patients in BMI 31‑32 have one of the required diagnoses."
    else:
        viol = bmi_grp[~condition]
        expl = f"{len(viol)} patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """The maximum systolic blood pressure among arthritis patients is 155 mmHg."""
    arthritis = df[df["diagnoses_set"].apply(lambda s: "arthritis" in s)]
    max_sys = arthritis["bp_systolic"].max()
    truth = max_sys == 155
    expl = f"Maximum systolic for arthritis patients is {max_sys}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """There are more patients with the diagnosis arthritis than any other diagnosis."""
    # Count patients per diagnosis (unique patient per diagnosis)
    diag_counts = {}
    for diags in df["diagnoses_set"]:
        for d in diags:
            diag_counts[d] = diag_counts.get(d, 0) + 1
    arthritis_cnt = diag_counts.get("arthritis", 0)
    other_max = max([cnt for d, cnt in diag_counts.items() if d != "arthritis"], default=0)
    truth = arthritis_cnt > other_max
    expl = f"Arthritis patients: {arthritis_cnt}; highest other diagnosis count: {other_max}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """No diabetes patient has a systolic blood pressure below 130 mmHg."""
    diabetes = df[df["diagnoses_set"].apply(lambda s: "diabetes" in s)]
    condition = diabetes["bp_systolic"] >= 130
    truth = condition.all()
    if truth:
        expl = f"All {len(diabetes)} diabetes patients have systolic ≥130."
    else:
        viol = diabetes[~condition]
        expl = f"{len(viol)} diabetes patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """All patients with diastolic blood pressure of 92 mmHg have a diagnosis of either arthritis or diabetes."""
    dbp_92 = df[df["bp_diastolic"] == 92]
    condition = dbp_92["diagnoses_set"].apply(lambda s: "arthritis" in s or "diabetes" in s)
    truth = condition.all()
    if truth:
        expl = f"All {len(dbp_92)} patients with diastolic 92 have arthritis or diabetes."
    else:
        viol = dbp_92[~condition]
        expl = f"{len(viol)} patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """The youngest patient is 45 years old."""
    min_age = df["age"].min()
    truth = min_age == 45
    expl = f"Youngest age in data: {min_age}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """All patients with cholesterol below 180 mg/dL are either diagnosed with migraine or asthma."""
    low_chol = df[df["cholesterol_mg_dl"] < 180]
    condition = low_chol["diagnoses_set"].apply(lambda s: "migraine" in s or "asthma" in s)
    truth = condition.all()
    if truth:
        expl = f"All {len(low_chol)} low‑cholesterol patients have migraine or asthma."
    else:
        viol = low_chol[~condition]
        expl = f"{len(viol)} patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """There is exactly one patient with cholesterol 210 mg/dL."""
    cnt = (df["cholesterol_mg_dl"] == 210).sum()
    truth = cnt == 1
    expl = f"Found {cnt} patient(s) with cholesterol 210."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """If a patient is a smoker, then their systolic blood pressure is at least 112 mmHg."""
    smokers = df[df["smoker_bool"]]
    condition = smokers["bp_systolic"] >= 112
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have systolic ≥112."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """All patients with a cholesterol above 240 mg/dL are diagnosed with hypertension."""
    high_chol = df[df["cholesterol_mg_dl"] > 240]
    condition = high_chol["diagnoses_set"].apply(lambda s: "hypertension" in s)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_chol)} patients >240 have hypertension."
    else:
        viol = high_chol[~condition]
        expl = f"{len(viol)} patients violate (IDs: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_41.csv")
    df = _prepare_df(df)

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
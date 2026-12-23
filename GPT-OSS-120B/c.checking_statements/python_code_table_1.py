import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_smoker(series: pd.Series) -> pd.Series:
    mapping = {
        "yes": True, "y": True, "true": True, "1": True,
        "no": False, "n": False, "false": False, "0": False
    }
    return series.astype(str).str.lower().map(mapping).fillna(False)

def has_diag(df, term):
    return df["diagnosis"].astype(str).str.contains(term, case=False, na=False)

def stmt_1(df):
    """1. All asthma patients are non-smokers."""
    asthma = df[has_diag(df, "asthma")]
    if asthma.empty:
        return True, "No asthma patients in data, condition vacuously true."
    condition = ~asthma["smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients are non‑smokers."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patient(s) are smokers (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_2(df):
    """2. Most arthritis patients are non-smokers."""
    arthritis = df[has_diag(df, "arthritis")]
    if arthritis.empty:
        return True, "No arthritis patients in data, condition vacuously true."
    non_smokers = arthritis["smoker"] == False
    proportion = non_smokers.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of {len(arthritis)} arthritis patients are non‑smokers."
    return truth, expl

def stmt_3(df):
    """3. There exists at least one diabetes patient who is a smoker."""
    diabetes_smoker = df[has_diag(df, "diabetes") & df["smoker"]]
    truth = not diabetes_smoker.empty
    expl = f"Found {len(diabetes_smoker)} diabetes patient(s) who smoke." if truth else "No diabetes patient is a smoker."
    return truth, expl

def stmt_4(df):
    """4. No hypertension patient is a smoker."""
    hypertension = df[has_diag(df, "hypertension")]
    if hypertension.empty:
        return True, "No hypertension patients in data."
    smokers = hypertension["smoker"]
    truth = not smokers.any()
    expl = f"{smokers.sum()} hypertension patient(s) are smokers." if not truth else "All hypertension patients are non‑smokers."
    return truth, expl

def stmt_5(df):
    """5. If a patient is a smoker, their cholesterol level is at least 182 mg/dL."""
    smokers = df[df["smoker"]]
    if smokers.empty:
        return True, "No smokers in data."
    condition = smokers["cholesterol_mg_dl"] >= 182
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol ≥182."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smoker(s) have cholesterol <182 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_6(df):
    """6. All patients with BMI greater than 33 have cholesterol of at least 179 mg/dL."""
    high_bmi = df[df["bmi"] > 33]
    if high_bmi.empty:
        return True, "No patients with BMI >33."
    condition = high_bmi["cholesterol_mg_dl"] >= 179
    truth = condition.all()
    if truth:
        expl = f"All {len(high_bmi)} high‑BMI patients meet the cholesterol threshold."
    else:
        viol = high_bmi[~condition]
        expl = f"{len(viol)} patient(s) with BMI>33 have cholesterol <179 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_7(df):
    """7. No patient with cholesterol below 180 mg/dL is a smoker."""
    low_chol = df[df["cholesterol_mg_dl"] < 180]
    if low_chol.empty:
        return True, "No patients with cholesterol <180."
    smokers = low_chol["smoker"]
    truth = not smokers.any()
    expl = f"{smokers.sum()} low‑cholesterol patient(s) are smokers." if not truth else "All low‑cholesterol patients are non‑smokers."
    return truth, expl

def stmt_8(df):
    """8. All patients aged 70 or older have cholesterol above 230 mg/dL."""
    senior = df[df["age"] >= 70]
    if senior.empty:
        return True, "No patients aged ≥70."
    condition = senior["cholesterol_mg_dl"] > 230
    truth = condition.all()
    if truth:
        expl = f"All {len(senior)} senior patients have cholesterol >230."
    else:
        viol = senior[~condition]
        expl = f"{len(viol)} senior patient(s) have cholesterol ≤230 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_9(df):
    """9. All patients with systolic blood pressure above 140 have either diabetes or arthritis."""
    high_sys = df[df["bp_systolic"] > 140]
    if high_sys.empty:
        return True, "No patients with systolic BP >140."
    has_cond = has_diag(high_sys, "diabetes") | has_diag(high_sys, "arthritis")
    truth = has_cond.all()
    if truth:
        expl = f"All {len(high_sys)} high‑systolic patients have diabetes or arthritis."
    else:
        viol = high_sys[~has_cond]
        expl = f"{len(viol)} patient(s) lack both diagnoses (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_10(df):
    """10. There exists at least one patient with BMI between 20 and 25 who is a smoker."""
    target = df[df["bmi"].between(20, 25, inclusive="both") & df["smoker"]]
    truth = not target.empty
    expl = f"Found {len(target)} smoker(s) with BMI 20‑25." if truth else "No smoker with BMI 20‑25."
    return truth, expl

def stmt_11(df):
    """11. No patient with BMI below 25 has diastolic blood pressure above 90."""
    low_bmi = df[df["bmi"] < 25]
    if low_bmi.empty:
        return True, "No patients with BMI <25."
    condition = low_bmi["bp_diastolic"] <= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(low_bmi)} low‑BMI patients have diastolic ≤90."
    else:
        viol = low_bmi[~condition]
        expl = f"{len(viol)} low‑BMI patient(s) have diastolic >90 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_12(df):
    """12. All patients with cholesterol above 240 mg/dL are non-smokers."""
    high_chol = df[df["cholesterol_mg_dl"] > 240]
    if high_chol.empty:
        return True, "No patients with cholesterol >240."
    truth = (~high_chol["smoker"]).all()
    if truth:
        expl = f"All {len(high_chol)} high‑cholesterol patients are non‑smokers."
    else:
        viol = high_chol[high_chol["smoker"]]
        expl = f"{len(viol)} patient(s) with cholesterol >240 are smokers (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_13(df):
    """13. Most patients with BMI over 30 are non-smokers."""
    over30 = df[df["bmi"] > 30]
    if over30.empty:
        return True, "No patients with BMI >30."
    prop = (~over30["smoker"]).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of {len(over30)} BMI>30 patients are non‑smokers."
    return truth, expl

def stmt_14(df):
    """14. If a patient is diagnosed with migraine, their systolic blood pressure is below 130."""
    migraine = df[has_diag(df, "migraine")]
    if migraine.empty:
        return True, "No migraine patients."
    condition = migraine["bp_systolic"] < 130
    truth = condition.all()
    if truth:
        expl = f"All {len(migraine)} migraine patients have systolic <130."
    else:
        viol = migraine[~condition]
        expl = f"{len(viol)} migraine patient(s) have systolic ≥130 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_15(df):
    """15. All patients with diastolic blood pressure of 70 are diagnosed with arthritis."""
    dbp70 = df[df["bp_diastolic"] == 70]
    if dbp70.empty:
        return True, "No patients with diastolic BP =70."
    condition = has_diag(dbp70, "arthritis")
    truth = condition.all()
    if truth:
        expl = f"All {len(dbp70)} patients with DBP=70 have arthritis."
    else:
        viol = dbp70[~condition]
        expl = f"{len(viol)} patient(s) with DBP=70 lack arthritis (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_16(df):
    """16. No smoker has a BMI below 22.5."""
    smokers = df[df["smoker"]]
    if smokers.empty:
        return True, "No smokers in data."
    condition = smokers["bmi"] >= 22.5
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI ≥22.5."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smoker(s) have BMI <22.5 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_17(df):
    """17. Most patients older than 60 have cholesterol above 200 mg/dL."""
    older = df[df["age"] > 60]
    if older.empty:
        return True, "No patients older than 60."
    prop = (older["cholesterol_mg_dl"] > 200).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of {len(older)} patients >60 have cholesterol >200."
    return truth, expl

def stmt_18(df):
    """18. All patients with diastolic blood pressure of 91 are non-smokers."""
    dbp91 = df[df["bp_diastolic"] == 91]
    if dbp91.empty:
        return True, "No patients with diastolic BP =91."
    truth = (~dbp91["smoker"]).all()
    if truth:
        expl = f"All {len(dbp91)} patients with DBP=91 are non‑smokers."
    else:
        viol = dbp91[dbp91["smoker"]]
        expl = f"{len(viol)} patient(s) with DBP=91 are smokers (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_19(df):
    """19. If a patient is non-smoker, their diastolic blood pressure is at most 91."""
    nonsmokers = df[~df["smoker"]]
    if nonsmokers.empty:
        return True, "All patients are smokers."
    condition = nonsmokers["bp_diastolic"] <= 91
    truth = condition.all()
    if truth:
        expl = f"All {len(nonsmokers)} non‑smokers have diastolic ≤91."
    else:
        viol = nonsmokers[~condition]
        expl = f"{len(viol)} non‑smoker(s) have diastolic >91 (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def stmt_20(df):
    """20. All patients with cholesterol exactly 179 mg/dL are non-smokers."""
    exact179 = df[df["cholesterol_mg_dl"] == 179]
    if exact179.empty:
        return True, "No patients with cholesterol =179."
    truth = (~exact179["smoker"]).all()
    if truth:
        expl = f"All {len(exact179)} patients with cholesterol 179 are non‑smokers."
    else:
        viol = exact179[exact179["smoker"]]
        expl = f"{len(viol)} patient(s) with cholesterol 179 are smokers (ids: {', '.join(map(str, viol['patient_id']))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_1.csv")
    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Normalize smoker column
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
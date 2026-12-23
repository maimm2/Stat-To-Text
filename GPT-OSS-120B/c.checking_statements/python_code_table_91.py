import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def to_bool(series):
    return series.astype(str).str.lower().isin(['yes', 'y', 'true', '1', 't'])

def stmt_1(df):
    """1. All hypertension patients have diastolic blood pressure of at least 75 mmHg."""
    subset = df[df["diagnosis"].str.lower() == "hypertension"]
    condition = subset["bp_diastolic"] >= 75
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have diastolic ≥75."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients violate (diastolic values: {viol['bp_diastolic'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. There exists at least one smoker with cholesterol greater than 230 mg/dL."""
    subset = df[df["smoker"] & (df["cholesterol_mg_dl"] > 230)]
    truth = not subset.empty
    expl = f"{len(subset)} smoker(s) have cholesterol >230." if truth else "No smoker has cholesterol >230."
    return truth, expl

def stmt_3(df):
    """3. Most patients have a BMI greater than 25."""
    total = len(df)
    count = (df["bmi"] > 25).sum()
    truth = count / total > 0.5
    expl = f"{count}/{total} ({count/total:.1%}) have BMI >25."
    return truth, expl

def stmt_4(df):
    """4. No arthritis patient is a smoker."""
    subset = df[df["diagnosis"].str.lower() == "arthritis"]
    condition = ~subset["smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} arthritis patients are non‑smokers."
    else:
        viol = subset[subset["smoker"]]
        expl = f"{len(viol)} arthritis patient(s) are smokers (ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_5(df):
    """5. All migraine patients are younger than 70 years old."""
    subset = df[df["diagnosis"].str.lower() == "migraine"]
    condition = subset["age"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients are <70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} migraine patient(s) are ≥70 (ages: {viol['age'].tolist()})."
    return truth, expl

def stmt_6(df):
    """6. If a patient is a smoker, then their cholesterol level is at least 188 mg/dL."""
    smokers = df[df["smoker"]]
    condition = smokers["cholesterol_mg_dl"] >= 188
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol ≥188."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smoker(s) have cholesterol <188 (values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. There exists at least one patient with a systolic pressure above 150 mmHg and a diastolic pressure above 90 mmHg."""
    subset = df[(df["bp_systolic"] > 150) & (df["bp_diastolic"] > 90)]
    truth = not subset.empty
    expl = f"{len(subset)} patient(s) meet both criteria." if truth else "No patient meets both criteria."
    return truth, expl

def stmt_8(df):
    """8. Most smokers have a diagnosis other than hypertension."""
    smokers = df[df["smoker"]]
    total = len(smokers)
    count = (smokers["diagnosis"].str.lower() != "hypertension").sum()
    truth = count / total > 0.5 if total > 0 else False
    expl = f"{count}/{total} ({count/total:.1%}) of smokers are not hypertension." if total else "No smokers in data."
    return truth, expl

def stmt_9(df):
    """9. No patient with cholesterol below 185 mg/dL has a systolic pressure below 120 mmHg."""
    subset = df[df["cholesterol_mg_dl"] < 185]
    condition = subset["bp_systolic"] >= 120
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol <185 have systolic ≥120."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_10(df):
    """10. There exists a patient whose BMI is exactly 24.0."""
    subset = df[df["bmi"] == 24.0]
    truth = not subset.empty
    expl = f"{len(subset)} patient(s) have BMI exactly 24.0." if truth else "No patient has BMI exactly 24.0."
    return truth, expl

def stmt_11(df):
    """11. All patients with cholesterol above 230 mg/dL have a diagnosis of either asthma or diabetes."""
    subset = df[df["cholesterol_mg_dl"] > 230]
    allowed = {"asthma", "diabetes"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol >230 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) have disallowed diagnoses (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_12(df):
    """12. Most patients with a systolic pressure of at least 150 mmHg have a diastolic pressure of at least 90 mmHg."""
    subset = df[df["bp_systolic"] >= 150]
    total = len(subset)
    count = (subset["bp_diastolic"] >= 90).sum()
    truth = count / total > 0.5 if total > 0 else False
    expl = f"{count}/{total} ({count/total:.1%}) have diastolic ≥90." if total else "No patients with systolic ≥150."
    return truth, expl

def stmt_13(df):
    """13. No diabetic patient is a non‑smoker."""
    subset = df[df["diagnosis"].str.lower() == "diabetes"]
    condition = subset["smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetic patients are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} diabetic patient(s) are non‑smokers (ids: {viol['patient_id'].tolist()})."
    return truth, expl

def stmt_14(df):
    """14. All patients with a BMI over 33 have a diagnosis of either arthritis or diabetes."""
    subset = df[df["bmi"] > 33]
    allowed = {"arthritis", "diabetes"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI >33 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) have disallowed diagnoses (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_15(df):
    """15. If a patient is under 30 years old, then their cholesterol level is below 220 mg/dL."""
    subset = df[df["age"] < 30]
    condition = subset["cholesterol_mg_dl"] < 220
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients under 30 have cholesterol <220."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) under 30 have cholesterol ≥220 (values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_16(df):
    """16. Most patients whose cholesterol is between 210 and 220 mg/dL have a diagnosis of arthritis or migraine."""
    subset = df[(df["cholesterol_mg_dl"] >= 210) & (df["cholesterol_mg_dl"] <= 220)]
    total = len(subset)
    allowed = {"arthritis", "migraine"}
    count = subset["diagnosis"].str.lower().isin(allowed).sum()
    truth = count / total > 0.5 if total > 0 else False
    expl = f"{count}/{total} ({count/total:.1%}) have allowed diagnoses." if total else "No patients with cholesterol 210‑220."
    return truth, expl

def stmt_17(df):
    """17. There exists at least one patient who is both a smoker and has cholesterol above 230 mg/dL."""
    subset = df[df["smoker"] & (df["cholesterol_mg_dl"] > 230)]
    truth = not subset.empty
    expl = f"{len(subset)} patient(s) satisfy both conditions." if truth else "No patient satisfies both conditions."
    return truth, expl

def stmt_18(df):
    """18. All asthma patients have a systolic blood pressure between 143 and 144 mmHg."""
    subset = df[df["diagnosis"].str.lower() == "asthma"]
    condition = subset["bp_systolic"].between(143, 144, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients have systolic 143‑144."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} asthma patient(s) violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_19(df):
    """19. All patients with a diastolic pressure of exactly 90 mmHg have a diagnosis of hypertension, arthritis, or asthma."""
    subset = df[df["bp_diastolic"] == 90]
    allowed = {"hypertension", "arthritis", "asthma"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with diastolic 90 have allowed diagnoses."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) have disallowed diagnoses (diagnoses: {viol['diagnosis'].tolist()})."
    return truth, expl

def stmt_20(df):
    """20. Most patients with a systolic pressure below 130 mmHg have a cholesterol level below 225 mg/dL."""
    subset = df[df["bp_systolic"] < 130]
    total = len(subset)
    count = (subset["cholesterol_mg_dl"] < 225).sum()
    truth = count / total > 0.5 if total > 0 else False
    expl = f"{count}/{total} ({count/total:.1%}) have cholesterol <225." if total else "No patients with systolic <130."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_91.csv")
    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Convert smoker to boolean
    df["smoker"] = to_bool(df["smoker"])
    # Ensure diagnosis is string and lowercased for comparisons
    df["diagnosis"] = df["diagnosis"].astype(str).str.lower()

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
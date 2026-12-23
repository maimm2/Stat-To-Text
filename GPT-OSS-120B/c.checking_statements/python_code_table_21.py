import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with hypertension have systolic blood pressure of at least 148 mmHg."""
    subset = df[df["diagnosis"].str.lower() == "hypertension"]
    condition = subset["bp_systolic"] >= 148
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients satisfy systolic >= 148."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients violate (systolic values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All patients with diabetes have cholesterol levels between 207 mg/dL and 224 mg/dL."""
    subset = df[df["diagnosis"].str.lower() == "diabetes"]
    condition = subset["cholesterol_mg_dl"].between(207, 224, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetes patients have cholesterol in [207,224]."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} diabetes patients violate (cholesterol values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients (12 out of 15) have systolic blood pressure above 120 mmHg."""
    total = len(df)
    count = (df["bp_systolic"] > 120).sum()
    truth = total >= 15 and count >= 12
    expl = f"{count} out of {total} patients have systolic > 120."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All smokers have a body mass index of at least 24.8."""
    smokers = df[df["smoker"].str.lower() == "yes"]
    condition = smokers["bmi"] >= 24.8
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI >= 24.8."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (BMI values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All non‑smokers have systolic blood pressure of at least 112 mmHg."""
    nonsmokers = df[df["smoker"].str.lower() != "yes"]
    condition = nonsmokers["bp_systolic"] >= 112
    truth = condition.all()
    if truth:
        expl = f"All {len(nonsmokers)} non‑smokers have systolic >= 112."
    else:
        viol = nonsmokers[~condition]
        expl = f"{len(viol)} non‑smokers violate (systolic values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All patients with a BMI greater than 30 have a diagnosis of diabetes, hypertension, or asthma."""
    subset = df[df["bmi"] > 30]
    allowed = {"diabetes", "hypertension", "asthma"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI>30 have an allowed diagnosis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].tolist())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one patient with migraine whose diastolic blood pressure exceeds 90 mmHg."""
    subset = df[(df["diagnosis"].str.lower() == "migraine") & (df["bp_diastolic"] > 90)]
    truth = len(subset) >= 1
    expl = f"Found {len(subset)} migraine patient(s) with diastolic > 90."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients aged 60 years or older have cholesterol of at least 180 mg/dL."""
    subset = df[df["age"] >= 60]
    condition = subset["cholesterol_mg_dl"] >= 180
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients aged >=60 have cholesterol >= 180."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (cholesterol values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All patients have a BMI between 20 and 35."""
    condition = df["bmi"].between(20, 35, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} patients have BMI in [20,35]."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients violate (BMI values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All patients with cholesterol above 230 mg/dL have systolic blood pressure of at least 141 mmHg."""
    subset = df[df["cholesterol_mg_dl"] > 230]
    condition = subset["bp_systolic"] >= 141
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑cholesterol patients have systolic >= 141."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (systolic values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All patients whose diastolic blood pressure is exactly 70 mmHg have systolic blood pressure of 123 mmHg or less."""
    subset = df[df["bp_diastolic"] == 70]
    condition = subset["bp_systolic"] <= 123
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with diastolic 70 have systolic <= 123."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (systolic values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one patient with arthritis whose BMI is below 26."""
    subset = df[(df["diagnosis"].str.lower() == "arthritis") & (df["bmi"] < 26)]
    truth = len(subset) >= 1
    expl = f"Found {len(subset)} arthritis patient(s) with BMI < 26."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All patients with a systolic blood pressure of 154 mmHg have a diagnosis of either hypertension or diabetes."""
    subset = df[df["bp_systolic"] == 154]
    allowed = {"hypertension", "diabetes"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with systolic 154 have an allowed diagnosis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].tolist())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All patients with cholesterol below 200 mg/dL have a diagnosis of arthritis."""
    subset = df[df["cholesterol_mg_dl"] < 200]
    condition = subset["diagnosis"].str.lower() == "arthritis"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑cholesterol patients have arthritis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].tolist())})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with cholesterol between 200 mg/dL and 210 mg/dL have a diagnosis of diabetes, asthma, or migraine."""
    subset = df[df["cholesterol_mg_dl"].between(200, 210, inclusive="both")]
    allowed = {"diabetes", "asthma", "migraine"}
    condition = subset["diagnosis"].str.lower().isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients in cholesterol range have an allowed diagnosis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].tolist())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with a BMI under 22 who is a non‑smoker."""
    subset = df[(df["bmi"] < 22) & (df["smoker"].str.lower() != "yes")]
    truth = len(subset) >= 1
    expl = f"Found {len(subset)} patient(s) with BMI < 22 and non‑smoker."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All patients younger than 30 years have cholesterol levels above 200 mg/dL."""
    subset = df[df["age"] < 30]
    condition = subset["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients under 30 have cholesterol > 200."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (cholesterol values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients with asthma have diastolic blood pressure of at most 93 mmHg."""
    subset = df[df["diagnosis"].str.lower() == "asthma"]
    condition = subset["bp_diastolic"] <= 93
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients have diastolic <= 93."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diastolic values: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with hypertension have cholesterol levels above 180 mg/dL."""
    subset = df[df["diagnosis"].str.lower() == "hypertension"]
    condition = subset["cholesterol_mg_dl"] > 180
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have cholesterol > 180."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (cholesterol values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with migraine have a BMI of at least 25."""
    subset = df[df["diagnosis"].str.lower() == "migraine"]
    condition = subset["bmi"] >= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients have BMI >= 25."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (BMI values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_21.csv")
    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Ensure smoker column is string for case‑insensitive checks
    df["smoker"] = df["smoker"].astype(str)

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
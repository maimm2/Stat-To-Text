import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def _to_bool(series: pd.Series) -> pd.Series:
    """Convert various string/integer representations to boolean."""
    s = series.astype(str).str.strip().str.lower()
    return s.isin({"true", "yes", "1", "y", "t"})

def stmt_1(df):
    """1. All patients with diagnosis hypertension have systolic blood pressure of at least 119 mmHg."""
    subset = df[df["diagnosis"] == "hypertension"]
    condition = subset["bp_systolic"] >= 119
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients satisfy the condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. No patient with diagnosis diabetes is a smoker."""
    subset = df[df["diagnosis"] == "diabetes"]
    smokers = _to_bool(subset["smoker"])
    truth = (~smokers).all()
    if truth:
        expl = f"No diabetes patient is a smoker."
    else:
        viol = subset[smokers]
        expl = f"{len(viol)} diabetes patients are smokers."
    return truth, expl

def stmt_3(df):
    """3. There exists at least one patient with arthritis whose cholesterol level is below 200 mg/dL."""
    subset = df[(df["diagnosis"] == "arthritis") & (df["cholesterol_mg_dl"] < 200)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} arthritis patient(s) with cholesterol <200."
    else:
        expl = "No arthritis patient has cholesterol <200."
    return truth, expl

def stmt_4(df):
    """4. All smokers have cholesterol ≤ 200 mg/dL."""
    smokers = df[_to_bool(df["smoker"])]
    condition = smokers["cholesterol_mg_dl"] <= 200
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have cholesterol ≤200."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_5(df):
    """5. Most patients have a BMI of 27 or higher."""
    condition = df["bmi"] >= 27
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of patients have BMI ≥27."
    return truth, expl

def stmt_6(df):
    """6. If a patient is younger than 30 years, then their cholesterol is at most 219 mg/dL."""
    subset = df[df["age"] < 30]
    condition = subset["cholesterol_mg_dl"] <= 219
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients under 30 satisfy cholesterol ≤219."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients under 30 violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. No patient with diagnosis asthma has a systolic blood pressure above 121 mmHg."""
    subset = df[df["diagnosis"] == "asthma"]
    condition = subset["bp_systolic"] <= 121
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} asthma patients have systolic ≤121."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} asthma patients violate (systolic values: {viol['bp_systolic'].tolist()})."
    return truth, expl

def stmt_8(df):
    """8. If a patient is a smoker, then their diagnosis is not diabetes."""
    smokers = df[_to_bool(df["smoker"])]
    condition = smokers["diagnosis"] != "diabetes"
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers are not diagnosed with diabetes."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers have diabetes diagnosis."
    return truth, expl

def stmt_9(df):
    """9. There exists at least one patient with systolic blood pressure exactly 119 mmHg."""
    truth = (df["bp_systolic"] == 119).any()
    expl = "At least one patient has systolic 119." if truth else "No patient has systolic 119."
    return truth, expl

def stmt_10(df):
    """10. All patients with diagnosis migraine are aged between 43 and 44 years inclusive."""
    subset = df[df["diagnosis"] == "migraine"]
    condition = subset["age"].between(43, 44, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients are aged 43‑44."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} migraine patients violate (ages: {viol['age'].tolist()})."
    return truth, expl

def stmt_11(df):
    """11. No patient with diagnosis arthritis has a diastolic blood pressure below 72 mmHg."""
    subset = df[df["diagnosis"] == "arthritis"]
    condition = subset["bp_diastolic"] >= 72
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} arthritis patients have diastolic ≥72."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} arthritis patients violate (diastolic values: {viol['bp_diastolic'].tolist()})."
    return truth, expl

def stmt_12(df):
    """12. Most patients have cholesterol levels above 190 mg/dL."""
    condition = df["cholesterol_mg_dl"] > 190
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of patients have cholesterol >190."
    return truth, expl

def stmt_13(df):
    """13. All patients aged 70 or older have cholesterol at least 196 mg/dL."""
    subset = df[df["age"] >= 70]
    condition = subset["cholesterol_mg_dl"] >= 196
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients aged ≥70 satisfy cholesterol ≥196."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients aged ≥70 violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_14(df):
    """14. There exists at least one patient with cholesterol exactly 200 mg/dL."""
    truth = (df["cholesterol_mg_dl"] == 200).any()
    expl = "At least one patient has cholesterol 200." if truth else "No patient has cholesterol 200."
    return truth, expl

def stmt_15(df):
    """15. All patients with diagnosis diabetes have a BMI greater than 30."""
    subset = df[df["diagnosis"] == "diabetes"]
    condition = subset["bmi"] > 30
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetes patients have BMI >30."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} diabetes patients violate (BMI values: {viol['bmi'].tolist()})."
    return truth, expl

def stmt_16(df):
    """16. No patient with diagnosis hypertension has a cholesterol below 186 mg/dL."""
    subset = df[df["diagnosis"] == "hypertension"]
    condition = subset["cholesterol_mg_dl"] >= 186
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have cholesterol ≥186."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patients violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def stmt_17(df):
    """17. If a patient is younger than 25 and has arthritis, then they are a smoker."""
    subset = df[(df["age"] < 25) & (df["diagnosis"] == "arthritis")]
    condition = _to_bool(subset["smoker"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients <25 with arthritis are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients <25 with arthritis are not smokers."
    return truth, expl

def stmt_18(df):
    """18. Most patients have systolic blood pressure of 120 mmHg or higher."""
    condition = df["bp_systolic"] >= 120
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of patients have systolic ≥120."
    return truth, expl

def stmt_19(df):
    """19. All patients with cholesterol above 240 mg/dL are non-smokers."""
    subset = df[df["cholesterol_mg_dl"] > 240]
    condition = ~_to_bool(subset["smoker"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol >240 are non-smokers."
    else:
        viol = subset[_to_bool(subset["smoker"])]
        expl = f"{len(viol)} high‑cholesterol patients are smokers."
    return truth, expl

def stmt_20(df):
    """20. All patients with systolic blood pressure of 150 mmHg or higher have cholesterol below 200 mg/dL."""
    subset = df[df["bp_systolic"] >= 150]
    condition = subset["cholesterol_mg_dl"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with systolic ≥150 have cholesterol <200."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients with systolic ≥150 violate (cholesterol values: {viol['cholesterol_mg_dl'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_61.csv")

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ensure smoker column exists
    if "smoker" not in df.columns:
        raise KeyError("Column 'smoker' not found in the CSV.")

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
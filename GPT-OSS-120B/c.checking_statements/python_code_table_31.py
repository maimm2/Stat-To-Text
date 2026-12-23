import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_smoker(df: pd.DataFrame):
    # Create a boolean column for smoker status
    df["is_smoker"] = df["smoker"].astype(str).str.lower().isin(
        {"yes", "y", "true", "1", "smoker"}
    )
    return df

def stmt_1(df: pd.DataFrame):
    """1. For all individuals whose cholesterol is 176 mg/dL or lower, the diagnosis is asthma."""
    subset = df[df["cholesterol_mg_dl"] <= 176]
    condition = subset["diagnosis"] == "asthma"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol ≤176 have diagnosis asthma."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patients violate (diagnoses: {', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with hypertension who is a non‑smoker."""
    condition = (df["diagnosis"] == "hypertension") & (~df["is_smoker"])
    truth = condition.any()
    expl = f"{condition.sum()} matching patient(s) found." if truth else "No matching patient."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients in the table are smokers."""
    smokers = df["is_smoker"].sum()
    total = len(df)
    truth = smokers > total / 2
    expl = f"{smokers}/{total} patients are smokers."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No individual diagnosed with migraine has a BMI less than 21."""
    subset = df[df["diagnosis"] == "migraine"]
    condition = subset["bmi"] >= 21
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} migraine patients have BMI ≥21."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} migraine patient(s) have BMI <21 (min BMI {viol['bmi'].min()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a patient is a smoker, then their systolic blood pressure is at least 115 mm Hg."""
    smokers = df[df["is_smoker"]]
    condition = smokers["bp_systolic"] >= 115
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have systolic ≥115."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smoker(s) have systolic <115 (lowest {viol['bp_systolic'].min()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All patients with a systolic blood pressure of 115 mm Hg have a diagnosis of migraine."""
    subset = df[df["bp_systolic"] == 115]
    condition = subset["diagnosis"] == "migraine"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with systolic 115 have migraine."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) with systolic 115 have other diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one patient older than 65 who has asthma."""
    condition = (df["age"] > 65) & (df["diagnosis"] == "asthma")
    truth = condition.any()
    expl = f"{condition.sum()} matching patient(s) found." if truth else "No matching patient."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most patients have cholesterol levels above 200 mg/dL."""
    count = (df["cholesterol_mg_dl"] > 200).sum()
    truth = count > len(df) / 2
    expl = f"{count}/{len(df)} patients have cholesterol >200."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a patient’s BMI is above 30, then their diagnosis is asthma, migraine, or diabetes."""
    subset = df[df["bmi"] > 30]
    allowed = {"asthma", "migraine", "diabetes"}
    condition = subset["diagnosis"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with BMI>30 have an allowed diagnosis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) with BMI>30 have disallowed diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All patients with arthritis have cholesterol of at least 212 mg/dL."""
    subset = df[df["diagnosis"] == "arthritis"]
    condition = subset["cholesterol_mg_dl"] >= 212
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} arthritis patients have cholesterol ≥212."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} arthritis patient(s) have cholesterol <212 (min {viol['cholesterol_mg_dl'].min()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one non‑smoker whose cholesterol is below 180 mg/dL."""
    condition = (~df["is_smoker"]) & (df["cholesterol_mg_dl"] < 180)
    truth = condition.any()
    expl = f"{condition.sum()} matching patient(s) found." if truth else "No matching patient."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most patients have a systolic blood pressure between 115 and 150 mm Hg inclusive."""
    count = df["bp_systolic"].between(115, 150, inclusive="both").sum()
    truth = count > len(df) / 2
    expl = f"{count}/{len(df)} patients have systolic in [115,150]."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No patient with hypertension has a BMI below 22."""
    subset = df[df["diagnosis"] == "hypertension"]
    condition = subset["bmi"] >= 22
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} hypertension patients have BMI ≥22."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} hypertension patient(s) have BMI <22 (min {viol['bmi'].min()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a patient is younger than 30, then they are a smoker."""
    subset = df[df["age"] < 30]
    condition = subset["is_smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients younger than 30 are smokers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) younger than 30 are non‑smokers."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with cholesterol exactly 212 mg/dL have a diagnosis of asthma, arthritis, or hypertension."""
    subset = df[df["cholesterol_mg_dl"] == 212]
    allowed = {"asthma", "arthritis", "hypertension"}
    condition = subset["diagnosis"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with cholesterol 212 have an allowed diagnosis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) with cholesterol 212 have other diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient whose systolic pressure exceeds 150 mm Hg and diastolic pressure exceeds 95 mm Hg."""
    condition = (df["bp_systolic"] > 150) & (df["bp_diastolic"] > 95)
    truth = condition.any()
    expl = f"{condition.sum()} matching patient(s) found." if truth else "No matching patient."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most patients have a BMI between 20 and 30 inclusive."""
    count = df["bmi"].between(20, 30, inclusive="both").sum()
    truth = count > len(df) / 2
    expl = f"{count}/{len(df)} patients have BMI in [20,30]."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient’s diagnosis is diabetes, then their cholesterol is at least 194 mg/dL."""
    subset = df[df["diagnosis"] == "diabetes"]
    condition = subset["cholesterol_mg_dl"] >= 194
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} diabetes patients have cholesterol ≥194."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} diabetes patient(s) have cholesterol <194 (min {viol['cholesterol_mg_dl'].min()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with a systolic blood pressure of 156 mm Hg have arthritis."""
    subset = df[df["bp_systolic"] == 156]
    condition = subset["diagnosis"] == "arthritis"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} patients with systolic 156 have arthritis."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} patient(s) with systolic 156 have other diagnoses ({', '.join(viol['diagnosis'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one patient whose BMI is exactly 22.0."""
    # Use a tolerance for floating point equality
    condition = (df["bmi"] - 22.0).abs() < 1e-6
    truth = condition.any()
    expl = f"{condition.sum()} matching patient(s) found." if truth else "No matching patient."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_31.csv")
    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = normalize_smoker(df)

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
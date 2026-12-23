import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the marketing department have a performance rating of 3.8 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    viol = local[(local["department"] == "marketing") & (local["performance_rating"] < 3.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee with 10 or more years of experience who has a monthly salary of $10.1k or more."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    viol = local[(local["years_experience"] >= 10) & (local["monthly_salary_k"] < 10.1)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["years_experience", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all employees with 5 or more projects active, their monthly salary is $7.8k or more."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    viol = local[(local["projects_active"] >= 5) & (local["monthly_salary_k"] < 7.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["projects_active", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an employee is in the hr department, then their performance rating is 4.0 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("hr")
    consequent = local["performance_rating"].ge(4.0)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most employees have a performance rating of 4.0 or higher."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    viol = local[local["performance_rating"] < 4.0]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No employees in the operations department have a performance rating of 3.8 or lower."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    viol = local[(local["department"] == "operations") & (local["performance_rating"] <= 3.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If an employee has a monthly salary of $10.2k or more, then they have 2 or fewer projects active."""
    needed = ["monthly_salary_k", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "projects_active"])

    antecedent = local["monthly_salary_k"].ge(10.2)
    consequent = local["projects_active"].le(2)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["monthly_salary_k", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees with a performance rating of 4.8 or higher have 6 or more projects active."""
    needed = ["performance_rating", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "projects_active"])

    viol = local[(local["performance_rating"] >= 4.8) & (local["projects_active"] < 6)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one employee in the engineering department with a performance rating of 4.8 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    viol = local[(local["department"] == "engineering") & (local["performance_rating"] >= 4.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all employees with 14 remote days per month, their performance rating is 4.2 or higher."""
    needed = ["remote_days_month", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["remote_days_month", "performance_rating"])

    viol = local[(local["remote_days_month"] == 14) & (local["performance_rating"] < 4.2)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["remote_days_month", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If an employee has a performance rating of 4.3 or higher, then they have 5 or more remote days per month."""
    needed = ["performance_rating", "remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "remote_days_month"])

    antecedent = local["performance_rating"].ge(4.3)
    consequent = local["remote_days_month"].ge(5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most employees have a performance rating of 4.0 or higher."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    viol = local[local["performance_rating"] < 4.0]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No employees with a performance rating of 3.9 or lower have 11 or more remote days per month."""
    needed = ["performance_rating", "remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "remote_days_month"])

    viol = local[(local["performance_rating"] <= 3.9) & (local["remote_days_month"] >= 11)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If an employee is in the finance department, then their performance rating is 4.3 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("finance")
    consequent = local["performance_rating"].ge(4.3)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating of 4.7 or higher have 5 or more remote days per month."""
    needed = ["performance_rating", "remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "remote_days_month"])

    viol = local[(local["performance_rating"] >= 4.7) & (local["remote_days_month"] < 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee with a performance rating of 3.8 or lower who has 4 or fewer remote days per month."""
    needed = ["performance_rating", "remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "remote_days_month"])

    viol = local[(local["performance_rating"] <= 3.8) & (local["remote_days_month"] <= 4)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all employees with a monthly salary of $10.1k or more, their performance rating is 4.3 or higher."""
    needed = ["monthly_salary_k", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "performance_rating"])

    viol = local[(local["monthly_salary_k"] >= 10.1) & (local["performance_rating"] < 4.3)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["monthly_salary_k", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee has a performance rating of 4.2 or higher, then their monthly salary is $8.5k or more."""
    needed = ["performance_rating", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "monthly_salary_k"])

    antecedent = local["performance_rating"].ge(4.2)
    consequent = local["monthly_salary_k"].ge(8.5)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most employees have a monthly salary of $7.8k or more."""
    needed = ["monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    viol = local[local["monthly_salary_k"] < 7.8]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No employees with a performance rating of 4.0 or lower have a monthly salary of $10.1k or more."""
    needed = ["performance_rating", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "monthly_salary_k"])

    viol = local[(local["performance_rating"] <= 4.0) & (local["monthly_salary_k"] >= 10.1)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["performance_rating", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_59.csv")
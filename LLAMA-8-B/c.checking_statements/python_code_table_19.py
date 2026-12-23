import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the operations department have a performance rating of 4.1 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("operations")
    consequent = local["performance_rating"] >= 4.1

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee with 6 or more projects active."""
    needed = ["projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["projects_active"])

    consequent = local["projects_active"] >= 6

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees have a monthly salary of $5.9k or less."""
    needed = ["monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    consequent = local["monthly_salary_k"] <= 5.9

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No employees in the hr department have more than 3 projects active."""
    needed = ["department", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["projects_active"])

    antecedent = local["department"].astype(str).str.strip().eq("hr")
    consequent = local["projects_active"] <= 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "department", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an employee is in the operations department, then they have a performance rating of 4.1 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("operations")
    consequent = local["performance_rating"] >= 4.1

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with 11 or more years of experience have a monthly salary of $9.3k or more."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    antecedent = local["years_experience"] >= 11
    consequent = local["monthly_salary_k"] >= 9.3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "years_experience", "monthly_salary_k"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one employee in the finance department with a performance rating of 4.0 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("finance")
    consequent = local["performance_rating"] >= 4.0

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most employees have a performance rating of 4.0 or higher."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    consequent = local["performance_rating"] >= 4.0

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No employees with a performance rating of 4.3 have less than 3 projects active."""
    needed = ["performance_rating", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "projects_active"])

    antecedent = local["performance_rating"] == 4.3
    consequent = local["projects_active"] >= 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "performance_rating", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an employee has a monthly salary of $10.1k or more, then they have 5 or more projects active."""
    needed = ["monthly_salary_k", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "projects_active"])

    antecedent = local["monthly_salary_k"] >= 10.1
    consequent = local["projects_active"] >= 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "monthly_salary_k", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with 2 or fewer projects active have a performance rating of 3.8 or lower."""
    needed = ["projects_active", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["projects_active", "performance_rating"])

    antecedent = local["projects_active"] <= 2
    consequent = local["performance_rating"] <= 3.8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "projects_active", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one employee with a remote workday count of 13 or more."""
    needed = ["remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["remote_days_month"])

    consequent = local["remote_days_month"] >= 13

    viol = local[consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most employees have a remote workday count of 10 or less."""
    needed = ["remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["remote_days_month"])

    consequent = local["remote_days_month"] <= 10

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If an employee is in the engineering department, then they have a performance rating of 4.0 or higher."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("engineering")
    consequent = local["performance_rating"] >= 4.0

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "department", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating of 4.4 have 4 or more projects active."""
    needed = ["performance_rating", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "projects_active"])

    antecedent = local["performance_rating"] == 4.4
    consequent = local["projects_active"] >= 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "performance_rating", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee in the operations department with a remote workday count of 12 or more."""
    needed = ["department", "remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["remote_days_month"])

    antecedent = local["department"].astype(str).str.strip().eq("operations")
    consequent = local["remote_days_month"] >= 12

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "department", "remote_days_month"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No employees with a performance rating of 4.1 have more than 6 projects active."""
    needed = ["performance_rating", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "projects_active"])

    antecedent = local["performance_rating"] == 4.1
    consequent = local["projects_active"] <= 6

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "performance_rating", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee has 6 or more projects active, then they have a performance rating of 4.1 or higher."""
    needed = ["projects_active", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["projects_active", "performance_rating"])

    antecedent = local["projects_active"] >= 6
    consequent = local["performance_rating"] >= 4.1

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "projects_active", "performance_rating"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with a monthly salary of $9.3k or more have 3 or fewer projects active."""
    needed = ["monthly_salary_k", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "projects_active"])

    antecedent = local["monthly_salary_k"] >= 9.3
    consequent = local["projects_active"] <= 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["employee_id", "monthly_salary_k", "projects_active"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most employees have a performance rating of 4.3 or higher."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    consequent = local["performance_rating"] >= 4.3

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["employee_id", "performance_rating"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_19.csv")
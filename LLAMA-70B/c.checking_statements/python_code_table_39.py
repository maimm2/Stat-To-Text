import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the table have a monthly salary greater than $4,000."""
    needed = ["monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    truth = bool((local["monthly_salary_k"] > 4).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['monthly_salary_k'] <= 4])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee in the marketing department with a monthly salary greater than $10,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    marketing = local[local["department"].astype(str).str.strip().eq("marketing")]
    truth = bool((marketing["monthly_salary_k"] > 10).any())

    if truth:
        expl = f"Found at least one employee in the marketing department with a monthly salary greater than $10,000."
    else:
        expl = f"No employees in the marketing department have a monthly salary greater than $10,000."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all employees with more than 10 years of experience, their monthly salary is greater than $7,000."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    antecedent = local["years_experience"] > 10
    consequent = local["monthly_salary_k"] > 7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an employee is in the engineering department, then their monthly salary is greater than $8,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    antecedent = local["department"].astype(str).str.strip().eq("engineering")
    consequent = local["monthly_salary_k"] > 8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most employees in the table have a performance rating greater than 4.0."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    truth = bool((local["performance_rating"] > 4).mean() > 0.5)

    if truth:
        expl = f"Most employees have a performance rating greater than 4.0."
    else:
        expl = f"Most employees do not have a performance rating greater than 4.0."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No employee in the table has a performance rating less than 3.5."""
    needed = ["performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    truth = bool((local["performance_rating"] < 3.5).sum() == 0)

    if truth:
        expl = f"No employees have a performance rating less than 3.5."
    else:
        preview = local[local["performance_rating"] < 3.5][needed].to_dict(orient="records")
        expl = f"Found {len(local[local['performance_rating'] < 3.5])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All employees with more than 5 active projects have a monthly salary greater than $7,000."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    antecedent = local["projects_active"] > 5
    consequent = local["monthly_salary_k"] > 7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one employee in the finance department with a monthly salary less than $6,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    finance = local[local["department"].astype(str).str.strip().eq("finance")]
    truth = bool((finance["monthly_salary_k"] < 6).any())

    if truth:
        expl = f"Found at least one employee in the finance department with a monthly salary less than $6,000."
    else:
        expl = f"No employees in the finance department have a monthly salary less than $6,000."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all employees with a monthly salary greater than $9,000, their years of experience are greater than 5."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    antecedent = local["monthly_salary_k"] > 9
    consequent = local["years_experience"] > 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an employee is in the operations department, then their monthly salary is less than $11,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    antecedent = local["department"].astype(str).str.strip().eq("operations")
    consequent = local["monthly_salary_k"] < 11

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most employees in the table have less than 15 remote days per month."""
    needed = ["remote_days_month"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["remote_days_month"] = pd.to_numeric(local["remote_days_month"], errors="coerce")
    local = local.dropna(subset=["remote_days_month"])

    truth = bool((local["remote_days_month"] < 15).mean() > 0.5)

    if truth:
        expl = f"Most employees have less than 15 remote days per month."
    else:
        expl = f"Most employees do not have less than 15 remote days per month."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All employees with a performance rating greater than 4.5 have more than 2 active projects."""
    needed = ["performance_rating", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["performance_rating", "projects_active"])

    antecedent = local["performance_rating"] > 4.5
    consequent = local["projects_active"] > 2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one employee in the marketing department with a monthly salary greater than $9,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    marketing = local[local["department"].astype(str).str.strip().eq("marketing")]
    truth = bool((marketing["monthly_salary_k"] > 9).any())

    if truth:
        expl = f"Found at least one employee in the marketing department with a monthly salary greater than $9,000."
    else:
        expl = f"No employees in the marketing department have a monthly salary greater than $9,000."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all employees with more than 10 years of experience, their performance rating is greater than 4.0."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    antecedent = local["years_experience"] > 10
    consequent = local["performance_rating"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No employee in the table has more than 6 active projects and a monthly salary less than $8,000."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    truth = bool(((local["projects_active"] > 6) & (local["monthly_salary_k"] < 8)).sum() == 0)

    if truth:
        expl = f"No employees have more than 6 active projects and a monthly salary less than $8,000."
    else:
        preview = local[(local["projects_active"] > 6) & (local["monthly_salary_k"] < 8)][needed].to_dict(orient="records")
        expl = f"Found {len(local[(local['projects_active'] > 6) & (local['monthly_salary_k'] < 8)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees with a monthly salary greater than $10,000 have more than 4 active projects."""
    needed = ["monthly_salary_k", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "projects_active"])

    antecedent = local["monthly_salary_k"] > 10
    consequent = local["projects_active"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If an employee is in the hr department, then their monthly salary is less than $10,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    antecedent = local["department"].astype(str).str.strip().eq("hr")
    consequent = local["monthly_salary_k"] < 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most employees in the table have a monthly salary greater than $6,000."""
    needed = ["monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    truth = bool((local["monthly_salary_k"] > 6).mean() > 0.5)

    if truth:
        expl = f"Most employees have a monthly salary greater than $6,000."
    else:
        expl = f"Most employees do not have a monthly salary greater than $6,000."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one employee in the engineering department with a monthly salary greater than $9,000."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    engineering = local[local["department"].astype(str).str.strip().eq("engineering")]
    truth = bool((engineering["monthly_salary_k"] > 9).any())

    if truth:
        expl = f"Found at least one employee in the engineering department with a monthly salary greater than $9,000."
    else:
        expl = f"No employees in the engineering department have a monthly salary greater than $9,000."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all employees with a performance rating greater than 4.2, their years of experience are greater than 5."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    antecedent = local["performance_rating"] > 4.2
    consequent = local["years_experience"] > 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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
    main("./GPT-3-Tables/table_39.csv")
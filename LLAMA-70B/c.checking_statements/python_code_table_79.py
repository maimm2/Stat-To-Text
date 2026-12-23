import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the engineering department have a monthly salary greater than $6.5k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("engineering")
    viol = local[mask & ~(local["monthly_salary_k"] > 6.5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee in the finance department with more than 10 years of experience."""
    needed = ["department", "years_experience"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local = local.dropna(subset=["years_experience"])

    mask = local["department"].astype(str).str.strip().eq("finance")
    viol = local[mask & (local["years_experience"] > 10)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees with more than 10 years of experience have a performance rating greater than 4.0."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    mask = local["years_experience"] > 10
    viol = local[mask & ~(local["performance_rating"] > 4.0)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an employee is in the operations department, then they have more than 10 years of experience."""
    needed = ["department", "years_experience"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local = local.dropna(subset=["years_experience"])

    antecedent = local["department"].astype(str).str.strip().eq("operations")
    consequent = local["years_experience"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No employee in the marketing department has more than 5 years of experience."""
    needed = ["department", "years_experience"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local = local.dropna(subset=["years_experience"])

    mask = local["department"].astype(str).str.strip().eq("marketing")
    viol = local[mask & (local["years_experience"] > 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with a monthly salary greater than $9k are in either the engineering or marketing department."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["monthly_salary_k"] > 9
    viol = local[mask & ~(local["department"].astype(str).str.strip().isin(["engineering", "marketing"]))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one employee in the hr department with a performance rating greater than 4.5."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    mask = local["department"].astype(str).str.strip().eq("hr")
    viol = local[mask & (local["performance_rating"] > 4.5)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most employees with a performance rating greater than 4.5 have more than 5 years of experience."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    mask = local["performance_rating"] > 4.5
    viol = local[mask & ~(local["years_experience"] > 5)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee has more than 5 years of experience, then they have a monthly salary greater than $6k."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    antecedent = local["years_experience"] > 5
    consequent = local["monthly_salary_k"] > 6

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All employees with more than 5 active projects have a monthly salary greater than $7k."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    mask = local["projects_active"] > 5
    viol = local[mask & ~(local["monthly_salary_k"] > 7)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one employee in the finance department with a monthly salary less than $7k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("finance")
    viol = local[mask & (local["monthly_salary_k"] < 7)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most employees with a monthly salary greater than $8k have more than 4 active projects."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    mask = local["monthly_salary_k"] > 8
    viol = local[mask & ~(local["projects_active"] > 4)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If an employee is in the engineering department, then they have more than 3 active projects."""
    needed = ["department", "projects_active"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local = local.dropna(subset=["projects_active"])

    antecedent = local["department"].astype(str).str.strip().eq("engineering")
    consequent = local["projects_active"] > 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No employee with a monthly salary less than $6k has more than 5 active projects."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    mask = local["monthly_salary_k"] < 6
    viol = local[mask & (local["projects_active"] > 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating greater than 4.5 have more than 3 active projects."""
    needed = ["projects_active", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["projects_active", "performance_rating"])

    mask = local["performance_rating"] > 4.5
    viol = local[mask & ~(local["projects_active"] > 3)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee in the hr department with a monthly salary greater than $10k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("hr")
    viol = local[mask & (local["monthly_salary_k"] > 10)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local[mask])} applicable rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most employees with more than 10 years of experience have a performance rating greater than 4.2."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    mask = local["years_experience"] > 10
    viol = local[mask & ~(local["performance_rating"] > 4.2)]

    truth = len(local[mask]) - len(viol) >= len(viol)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee has a monthly salary greater than $9k, then they have more than 4 active projects."""
    needed = ["projects_active", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["projects_active"] = pd.to_numeric(local["projects_active"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["projects_active", "monthly_salary_k"])

    antecedent = local["monthly_salary_k"] > 9
    consequent = local["projects_active"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with more than 5 years of experience have a monthly salary greater than $5.5k."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    mask = local["years_experience"] > 5
    viol = local[mask & ~(local["monthly_salary_k"] > 5.5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[mask])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one employee in the operations department with a performance rating greater than 4.5."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    mask = local["department"].astype(str).str.strip().eq("operations")
    viol = local[mask & (local["performance_rating"] > 4.5)]

    truth = not bool(viol.empty)

    if truth:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} matching rows. Matching rows: {preview}."
    else:
        expl = f"No matching rows found. Checked {len(local[mask])} applicable rows."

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
    main("./GPT-3-Tables/table_79.csv")
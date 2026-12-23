import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the finance department have a monthly salary greater than $8.6k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("finance")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 8.6).all())

    if truth:
        expl = f"No violations found. Checked {len(salaries)} salaries."
    else:
        preview = salaries[salaries <= 8.6].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries <= 8.6])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee in the engineering department with a performance rating greater than 4.4."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    mask = local["department"].astype(str).str.strip().eq("engineering")
    ratings = local.loc[mask, "performance_rating"]

    truth = bool((ratings > 4.4).any())

    if truth:
        expl = f"Found at least one employee with a performance rating greater than 4.4."
    else:
        expl = f"No employees in the engineering department have a performance rating greater than 4.4."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees with more than 10 years of experience have a monthly salary greater than $9k."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    mask = local["years_experience"] > 10
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 9).mean() > 0.5)

    if truth:
        expl = f"Most employees with more than 10 years of experience have a monthly salary greater than $9k."
    else:
        preview = salaries[salaries <= 9].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries <= 9])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an employee is in the marketing department, then they have a monthly salary less than $10.3k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    antecedent = local["department"].astype(str).str.strip().eq("marketing")
    consequent = local["monthly_salary_k"] < 10.3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees in the marketing department."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No employees in the hr department have a monthly salary greater than $9k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("hr")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries <= 9).all())

    if truth:
        expl = f"No violations found. Checked {len(salaries)} salaries."
    else:
        preview = salaries[salaries > 9].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries > 9])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with a performance rating greater than 4.5 have more than 4 years of experience."""
    needed = ["years_experience", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["years_experience", "performance_rating"])

    antecedent = local["performance_rating"] > 4.5
    consequent = local["years_experience"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees with a performance rating greater than 4.5."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one employee in the operations department with a monthly salary less than $7k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("operations")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries < 7).any())

    if truth:
        expl = f"Found at least one employee with a monthly salary less than $7k."
    else:
        expl = f"No employees in the operations department have a monthly salary less than $7k."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most employees with a monthly salary greater than $9k have a performance rating greater than 4."""
    needed = ["monthly_salary_k", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "performance_rating"])

    mask = local["monthly_salary_k"] > 9
    ratings = local.loc[mask, "performance_rating"]

    truth = bool((ratings > 4).mean() > 0.5)

    if truth:
        expl = f"Most employees with a monthly salary greater than $9k have a performance rating greater than 4."
    else:
        preview = ratings[ratings <= 4].to_dict(orient="records")
        expl = f"Found {len(ratings[ratings <= 4])} violating ratings. Violating ratings: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee has more than 10 years of experience, then they have a monthly salary greater than $8k."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    antecedent = local["years_experience"] > 10
    consequent = local["monthly_salary_k"] > 8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees with more than 10 years of experience."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All employees in the engineering department have a monthly salary greater than $6.3k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("engineering")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 6.3).all())

    if truth:
        expl = f"No violations found. Checked {len(salaries)} salaries."
    else:
        preview = salaries[salaries <= 6.3].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries <= 6.3])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one employee in the finance department with a performance rating greater than 4.5."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    mask = local["department"].astype(str).str.strip().eq("finance")
    ratings = local.loc[mask, "performance_rating"]

    truth = bool((ratings > 4.5).any())

    if truth:
        expl = f"Found at least one employee with a performance rating greater than 4.5."
    else:
        expl = f"No employees in the finance department have a performance rating greater than 4.5."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most employees with a monthly salary less than $8k have a performance rating less than 4.5."""
    needed = ["monthly_salary_k", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "performance_rating"])

    mask = local["monthly_salary_k"] < 8
    ratings = local.loc[mask, "performance_rating"]

    truth = bool((ratings < 4.5).mean() > 0.5)

    if truth:
        expl = f"Most employees with a monthly salary less than $8k have a performance rating less than 4.5."
    else:
        preview = ratings[ratings >= 4.5].to_dict(orient="records")
        expl = f"Found {len(ratings[ratings >= 4.5])} violating ratings. Violating ratings: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If an employee is in the marketing department, then they have a performance rating greater than 4."""
    needed = ["department", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["performance_rating"])

    antecedent = local["department"].astype(str).str.strip().eq("marketing")
    consequent = local["performance_rating"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees in the marketing department."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No employees in the finance department have a monthly salary less than $8.6k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("finance")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries >= 8.6).all())

    if truth:
        expl = f"No violations found. Checked {len(salaries)} salaries."
    else:
        preview = salaries[salaries < 8.6].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries < 8.6])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating greater than 4.8 have a monthly salary greater than $8k."""
    needed = ["monthly_salary_k", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "performance_rating"])

    antecedent = local["performance_rating"] > 4.8
    consequent = local["monthly_salary_k"] > 8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees with a performance rating greater than 4.8."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee in the hr department with a monthly salary greater than $5k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("hr")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 5).any())

    if truth:
        expl = f"Found at least one employee with a monthly salary greater than $5k."
    else:
        expl = f"No employees in the hr department have a monthly salary greater than $5k."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most employees with more than 5 years of experience have a monthly salary greater than $7k."""
    needed = ["years_experience", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["years_experience"] = pd.to_numeric(local["years_experience"], errors="coerce")
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["years_experience", "monthly_salary_k"])

    mask = local["years_experience"] > 5
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 7).mean() > 0.5)

    if truth:
        expl = f"Most employees with more than 5 years of experience have a monthly salary greater than $7k."
    else:
        preview = salaries[salaries <= 7].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries <= 7])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee has a monthly salary greater than $10k, then they have a performance rating greater than 4."""
    needed = ["monthly_salary_k", "performance_rating"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local["performance_rating"] = pd.to_numeric(local["performance_rating"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k", "performance_rating"])

    antecedent = local["monthly_salary_k"] > 10
    consequent = local["performance_rating"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} employees with a monthly salary greater than $10k."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating employees. Violating employees: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees in the operations department have a monthly salary less than $7k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("operations")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries < 7).all())

    if truth:
        expl = f"No violations found. Checked {len(salaries)} salaries."
    else:
        preview = salaries[salaries >= 7].to_dict(orient="records")
        expl = f"Found {len(salaries[salaries >= 7])} violating salaries. Violating salaries: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one employee in the marketing department with a monthly salary greater than $8k."""
    needed = ["department", "monthly_salary_k"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["monthly_salary_k"] = pd.to_numeric(local["monthly_salary_k"], errors="coerce")
    local = local.dropna(subset=["monthly_salary_k"])

    mask = local["department"].astype(str).str.strip().eq("marketing")
    salaries = local.loc[mask, "monthly_salary_k"]

    truth = bool((salaries > 8).any())

    if truth:
        expl = f"Found at least one employee with a monthly salary greater than $8k."
    else:
        expl = f"No employees in the marketing department have a monthly salary greater than $8k."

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
    main("./GPT-3-Tables/table_29.csv")
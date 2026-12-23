import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All finance employees have a performance rating of 4.6 or higher."""
    finance = df[df["department"] == "finance"]
    condition = finance["performance_rating"] >= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees meet the rating threshold."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No marketing employee earns a monthly salary less than $5.0k."""
    marketing = df[df["department"] == "marketing"]
    condition = marketing["monthly_salary_k"] >= 5.0
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees earn ≥ $5.0k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees earn less (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. At least one engineering employee receives a monthly salary of $9.2k."""
    eng = df[df["department"] == "engineering"]
    condition = eng["monthly_salary_k"] == 9.2
    truth = condition.any()
    if truth:
        expl = "At least one engineering employee has a $9.2k salary."
    else:
        expl = "No engineering employee has a $9.2k salary."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most employees have a performance rating of 4.0 or higher."""
    condition = df["performance_rating"] >= 4.0
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} employees meet the rating (>{total/2})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All HR employees with more than five active projects have less than two years of experience."""
    hr = df[df["department"] == "HR"]
    subset = hr[hr["projects_active"] > 5]
    condition = subset["years_experience"] < 2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying HR employees have <2 years experience."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} HR employees violate (years: {', '.join(map(str, viol['years_experience'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The maximum number of remote work days per month is 14, and every employee with that amount belongs to the marketing department."""
    max_remote = df["remote_days_month"].max()
    truth_max = max_remote == 14
    employees_max = df[df["remote_days_month"] == max_remote]
    condition = employees_max["department"] == "marketing"
    truth_dept = condition.all()
    truth = truth_max and truth_dept
    if not truth_max:
        expl = f"The maximum remote days is {max_remote}, not 14."
    elif not truth_dept:
        viol = employees_max[~condition]
        expl = f"{len(viol)} employee(s) with 14 remote days are not in marketing (departments: {', '.join(viol['department'].tolist()))})."
    else:
        expl = "Maximum remote days is 14 and all such employees are in marketing."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No engineering employee has a performance rating below 4.0."""
    eng = df[df["department"] == "engineering"]
    condition = eng["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating ≥4.0."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees with a monthly salary of $9.0k or higher have a performance rating of at least 4.0."""
    subset = df[df["monthly_salary_k"] >= 9.0]
    condition = subset["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑salary employees meet the rating requirement."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The finance department has the highest average number of remote work days per month among all departments."""
    avg_remote = df.groupby("department")["remote_days_month"].mean()
    max_avg = avg_remote.max()
    finance_avg = avg_remote.get("finance", float("-inf"))
    truth = finance_avg == max_avg and (avg_remote == max_avg).sum() == 1
    if truth:
        expl = f"Finance average remote days ({finance_avg:.2f}) is the unique highest."
    else:
        expl = f"Finance average ({finance_avg:.2f}) is not the unique highest (max is {max_avg:.2f})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The employee with the lowest performance rating (3.7) works in the marketing department."""
    min_rating = df["performance_rating"].min()
    truth_min = min_rating == 3.7
    low_perf = df[df["performance_rating"] == min_rating]
    condition = low_perf["department"] == "marketing"
    truth_dept = condition.all()
    truth = truth_min and truth_dept
    if not truth_min:
        expl = f"The lowest rating is {min_rating}, not 3.7."
    elif not truth_dept:
        viol = low_perf[~condition]
        expl = f"{len(viol)} employee(s) with rating {min_rating} are not in marketing (departments: {', '.join(viol['department'].tolist()))})."
    else:
        expl = "Lowest rating is 3.7 and all such employees are in marketing."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with exactly two active projects have a monthly salary of at least $5.0k."""
    subset = df[df["projects_active"] == 2]
    condition = subset["monthly_salary_k"] >= 5.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with 2 projects meet the salary threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most employees work remotely at least ten days per month."""
    condition = df["remote_days_month"] >= 10
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} employees have ≥10 remote days (>{total/2})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No employee with less than three years of experience has a performance rating above 4.5."""
    subset = df[df["years_experience"] < 3]
    condition = subset["performance_rating"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑experience employees have rating ≤4.5."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees in the marketing department have at least two active projects."""
    marketing = df[df["department"] == "marketing"]
    condition = marketing["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have ≥2 projects."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees violate (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The median performance rating among HR employees is 4.2."""
    hr = df[df["department"] == "HR"]
    if hr.empty:
        return False, "No HR employees to compute median."
    median_val = hr["performance_rating"].median()
    truth = abs(median_val - 4.2) < 1e-6
    expl = f"HR median rating = {median_val:.2f}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Employees with remote days of 14 all have a performance rating of at least 4.2."""
    subset = df[df["remote_days_month"] == 14]
    if subset.empty:
        return False, "No employees with 14 remote days."
    condition = subset["performance_rating"] >= 4.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with 14 remote days meet rating ≥4.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The employee with the most years of experience (9.8) works in finance."""
    max_exp = df["years_experience"].max()
    truth_max = max_exp == 9.8
    top_exp = df[df["years_experience"] == max_exp]
    condition = top_exp["department"] == "finance"
    truth_dept = condition.all()
    truth = truth_max and truth_dept
    if not truth_max:
        expl = f"The maximum experience is {max_exp}, not 9.8."
    elif not truth_dept:
        viol = top_exp[~condition]
        expl = f"{len(viol)} top‑experience employee(s) not in finance (departments: {', '.join(viol['department'].tolist()))})."
    else:
        expl = "Maximum experience is 9.8 and the employee(s) are in finance."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All engineering employees have less than six years of experience."""
    eng = df[df["department"] == "engineering"]
    condition = eng["years_experience"] < 6
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have <6 years experience."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate (years: {', '.join(map(str, viol['years_experience'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The minimum performance rating across all employees is 3.7."""
    min_rating = df["performance_rating"].min()
    truth = abs(min_rating - 3.7) < 1e-6
    expl = f"Minimum rating = {min_rating:.2f}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Employees with a performance rating of 4.9 have exactly four active projects."""
    subset = df[df["performance_rating"] == 4.9]
    if subset.empty:
        return False, "No employees with rating 4.9."
    condition = subset["projects_active"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with rating 4.9 have exactly 4 projects."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_89.csv")
    # Convert numeric columns
    numeric_cols = ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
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
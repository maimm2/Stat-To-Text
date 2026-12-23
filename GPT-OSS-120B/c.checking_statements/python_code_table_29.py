import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All finance employees have a performance rating of at most 4.8."""
    finance = df[df["department"] == "Finance"]
    condition = finance["performance_rating"] <= 4.8
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees have rating ≤ 4.8."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees exceed 4.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There is at least one engineering employee earning a monthly salary below 7.0 k."""
    cond = (df["department"] == "Engineering") & (df["monthly_salary_k"] < 7.0)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} engineering employee(s) with salary < 7.0 k."
    else:
        expl = "No engineering employee earns below 7.0 k."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees have a performance rating of 4.0 or higher."""
    total = len(df)
    high = (df["performance_rating"] >= 4.0).sum()
    truth = high > total / 2
    expl = f"{high} out of {total} employees (>{total/2}) have rating ≥ 4.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No HR employee has more than two active projects."""
    hr = df[df["department"] == "HR"]
    condition = hr["projects_active"] <= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have ≤ 2 active projects."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employee(s) exceed 2 projects (counts: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an employee has more than five active projects, then their performance rating is at least 4.4."""
    cond = (df["projects_active"] > 5) & (df["performance_rating"] < 4.4)
    violations = df[cond]
    truth = violations.empty
    if truth:
        expl = "No employee with >5 projects has rating < 4.4."
    else:
        expl = f"{len(violations)} employee(s) violate (projects: {', '.join(map(str, violations['projects_active'].tolist()))}, rating: {', '.join(map(str, violations['performance_rating'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with more than ten years of experience earn at least 8.6 k per month."""
    experienced = df[df["years_experience"] > 10]
    condition = experienced["monthly_salary_k"] >= 8.6
    truth = condition.all()
    if truth:
        expl = f"All {len(experienced)} experienced employees earn ≥ 8.6 k."
    else:
        viol = experienced[~condition]
        expl = f"{len(viol)} experienced employee(s) earn less (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There is at least one employee who works remotely fourteen days per month."""
    truth = (df["remote_days_month"] == 14).any()
    if truth:
        expl = f"Found { (df['remote_days_month'] == 14).sum() } employee(s) with 14 remote days."
    else:
        expl = "No employee works remotely 14 days."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. More than half of the employees work remotely at least ten days each month."""
    total = len(df)
    remote_enough = (df["remote_days_month"] >= 10).sum()
    truth = remote_enough > total / 2
    expl = f"{remote_enough} out of {total} employees (>{total/2}) have ≥10 remote days."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee’s monthly salary is below 6.0 k, then they work in marketing."""
    cond = (df["monthly_salary_k"] < 6.0) & (df["department"] != "Marketing")
    violations = df[cond]
    truth = violations.empty
    if truth:
        expl = "All employees earning <6.0 k are in Marketing."
    else:
        expl = f"{len(violations)} employee(s) earn <6.0 k but are not in Marketing (departments: {', '.join(violations['department'].tolist())})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All operations employees have a performance rating above 4.0."""
    ops = df[df["department"] == "Operations"]
    condition = ops["performance_rating"] > 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have rating > 4.0."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employee(s) have rating ≤ 4.0 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists an employee with exactly two active projects and a performance rating above 4.5."""
    cond = (df["projects_active"] == 2) & (df["performance_rating"] > 4.5)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} employee(s) meeting the criteria."
    else:
        expl = "No employee has exactly 2 projects and rating > 4.5."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Marketing is the most common department among the employees."""
    dept_counts = df["department"].value_counts()
    marketing_count = dept_counts.get("Marketing", 0)
    max_count = dept_counts.max()
    truth = marketing_count == max_count and (dept_counts == max_count).sum() == 1
    if truth:
        expl = f"Marketing has the highest count ({marketing_count}) uniquely."
    else:
        expl = f"Marketing count = {marketing_count}; highest count = {max_count} (departments with highest: {', '.join(dept_counts[dept_counts == max_count].index.tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If an employee’s performance rating is 4.9, then they work in HR."""
    cond = (df["performance_rating"] == 4.9) & (df["department"] != "HR")
    violations = df[cond]
    truth = violations.empty
    if truth:
        expl = "All employees with rating 4.9 are in HR."
    else:
        expl = f"{len(violations)} employee(s) have rating 4.9 but are not in HR (departments: {', '.join(violations['department'].tolist())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No employee with less than two years of experience earns more than 9.0 k per month."""
    cond = (df["years_experience"] < 2) & (df["monthly_salary_k"] > 9.0)
    violations = df[cond]
    truth = violations.empty
    if truth:
        expl = "All employees with <2 years experience earn ≤ 9.0 k."
    else:
        expl = f"{len(violations)} employee(s) violate (salary: {', '.join(map(str, violations['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There is a finance employee who has exactly four active projects."""
    cond = (df["department"] == "Finance") & (df["projects_active"] == 4)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} finance employee(s) with 4 active projects."
    else:
        expl = "No finance employee has exactly 4 active projects."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Every marketing employee has between one and six active projects."""
    marketing = df[df["department"] == "Marketing"]
    condition = marketing["projects_active"].between(1, 6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have 1‑6 active projects."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employee(s) violate (counts: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All employees with a performance rating of 3.9 earn at most 10.3 k per month."""
    rating_39 = df[df["performance_rating"] == 3.9]
    condition = rating_39["monthly_salary_k"] <= 10.3
    truth = condition.all()
    if truth:
        expl = f"All {len(rating_39)} employees with rating 3.9 earn ≤ 10.3 k."
    else:
        viol = rating_39[~condition]
        expl = f"{len(viol)} employee(s) with rating 3.9 earn more (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There is at least one employee with exactly five active projects and a performance rating of at least 4.1."""
    cond = (df["projects_active"] == 5) & (df["performance_rating"] >= 4.1)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} employee(s) meeting the criteria."
    else:
        expl = "No employee has exactly 5 projects and rating ≥ 4.1."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. More employees have a performance rating of 4.2 or higher than those with a rating below 4.2."""
    high = (df["performance_rating"] >= 4.2).sum()
    low = (df["performance_rating"] < 4.2).sum()
    truth = high > low
    expl = f"{high} employees ≥4.2 vs {low} employees <4.2."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If an employee works remotely five days a month, then they are in either marketing or HR."""
    cond = (df["remote_days_month"] == 5) & (~df["department"].isin(["Marketing", "HR"]))
    violations = df[cond]
    truth = violations.empty
    if truth:
        expl = "All employees with 5 remote days belong to Marketing or HR."
    else:
        expl = f"{len(violations)} employee(s) with 5 remote days are in other departments ({', '.join(violations['department'].tolist())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_29.csv")
    # Convert columns that should be numeric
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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All engineering employees have a performance rating of at least 3.7."""
    eng = df[df["department"] == "engineering"]
    condition = eng["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees meet the rating threshold."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All operations employees have a monthly salary of at least 6.9 k."""
    ops = df[df["department"] == "operations"]
    condition = ops["monthly_salary_k"] >= 6.9
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees earn ≥6.9k."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employees violate (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one finance employee with more than 12 remote days per month."""
    fin = df[df["department"] == "finance"]
    condition = fin["remote_days_month"] > 12
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} finance employee(s) have >12 remote days."
    else:
        expl = "No finance employee has >12 remote days."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most employees (11 out of 15) have a performance rating of 4.0 or higher."""
    total = len(df)
    high = (df["performance_rating"] >= 4.0).sum()
    truth = (total == 15) and (high == 11)
    if truth:
        expl = f"Exactly 11 of 15 employees have rating ≥4.0."
    else:
        expl = f"Dataset has {total} employees; {high} have rating ≥4.0. Expected 11 of 15."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Every employee with more than 5 active projects earns a monthly salary of at least 5.3 k."""
    subset = df[df["projects_active"] > 5]
    condition = subset["monthly_salary_k"] >= 5.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with >5 projects earn ≥5.3k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No employee with less than 3 years of experience has a performance rating below 4.0."""
    subset = df[df["years_experience"] < 3]
    condition = subset["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with <3 years have rating ≥4.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The highest monthly salary (10.5 k) belongs to an operations employee who is handling 6 projects."""
    max_salary = df["monthly_salary_k"].max()
    rows = df[df["monthly_salary_k"] == max_salary]
    condition = (max_salary == 10.5) and (rows["department"] == "operations").all() and (rows["projects_active"] == 6).all()
    truth = condition
    if truth:
        expl = f"Highest salary is 10.5k, held by {len(rows)} operations employee(s) with 6 projects."
    else:
        expl = f"Highest salary is {max_salary}k (expected 10.5k) or not all belong to operations with 6 projects."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The lowest performance rating (3.7) is shared by one engineering employee and one operations employee."""
    min_rating = df["performance_rating"].min()
    rows = df[df["performance_rating"] == min_rating]
    depts = set(rows["department"])
    truth = (min_rating == 3.7) and (len(rows) == 2) and (depts == {"engineering", "operations"})
    if truth:
        expl = f"Rating 3.7 appears exactly twice: one engineering and one operations employee."
    else:
        expl = f"Rating {min_rating} appears {len(rows)} times in departments {depts} (expected 2 in eng & ops)."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All finance employees have a performance rating of at least 4.0."""
    fin = df[df["department"] == "finance"]
    condition = fin["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees meet the rating threshold."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one marketing employee with more than 10 remote days per month."""
    mkt = df[df["department"] == "marketing"]
    condition = mkt["remote_days_month"] > 10
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} marketing employee(s) have >10 remote days."
    else:
        expl = "No marketing employee has >10 remote days."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. HR employees have the lowest average monthly salary among all departments."""
    avg_by_dept = df.groupby("department")["monthly_salary_k"].mean()
    min_avg = avg_by_dept.min()
    hr_avg = avg_by_dept.get("hr", None)
    truth = (hr_avg is not None) and (hr_avg == min_avg) and (list(avg_by_dept[avg_by_dept == min_avg].index) == ["hr"])
    if truth:
        expl = f"HR average salary {hr_avg:.2f}k is uniquely the lowest."
    else:
        expl = f"HR average salary {hr_avg:.2f}k is not the unique lowest (lowest is {min_avg:.2f}k in {list(avg_by_dept[avg_by_dept == min_avg].index)})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The maximum number of remote days (13) is observed among finance employees."""
    max_remote = df["remote_days_month"].max()
    rows = df[df["remote_days_month"] == max_remote]
    condition = (max_remote == 13) and (rows["department"] == "finance").all()
    truth = condition
    if truth:
        expl = f"Maximum remote days 13 observed only in finance ({len(rows)} employee(s))."
    else:
        expl = f"Maximum remote days is {max_remote} (expected 13) or not all belong to finance."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Employees with exactly 2 active projects have performance ratings ranging from 3.8 to 4.3."""
    subset = df[df["projects_active"] == 2]
    if subset.empty:
        truth = False
        expl = "No employee has exactly 2 active projects."
    else:
        min_rating = subset["performance_rating"].min()
        max_rating = subset["performance_rating"].max()
        truth = (min_rating >= 3.8) and (max_rating <= 4.3)
        if truth:
            expl = f"{len(subset)} employees have ratings between 3.8 and 4.3 (min {min_rating}, max {max_rating})."
        else:
            expl = f"Ratings out of range: min {min_rating}, max {max_rating}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No engineering employee works more than 12 remote days in a month."""
    eng = df[df["department"] == "engineering"]
    condition = eng["remote_days_month"] <= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have ≤12 remote days."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees exceed 12 remote days (values: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The average years of experience for operations employees exceeds 9 years."""
    ops = df[df["department"] == "operations"]
    avg_exp = ops["years_experience"].mean()
    truth = avg_exp > 9
    if truth:
        expl = f"Operations average experience is {avg_exp:.2f} years (>9)."
    else:
        expl = f"Operations average experience is {avg_exp:.2f} years (not >9)."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees earning above 9 k per month have a performance rating of at least 4.0."""
    high_earners = df[df["monthly_salary_k"] > 9]
    condition = high_earners["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(high_earners)} employees earning >9k have rating ≥4.0."
    else:
        viol = high_earners[~condition]
        expl = f"{len(viol)} high earners violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one marketing employee with more than 12 years of experience."""
    mkt = df[df["department"] == "marketing"]
    condition = mkt["years_experience"] > 12
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} marketing employee(s) have >12 years of experience."
    else:
        expl = "No marketing employee has >12 years of experience."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Finance and operations departments share the highest average number of active projects (5.0)."""
    avg_projects = df.groupby("department")["projects_active"].mean()
    max_avg = avg_projects.max()
    fin_avg = avg_projects.get("finance", None)
    ops_avg = avg_projects.get("operations", None)
    truth = (fin_avg == max_avg) and (ops_avg == max_avg) and (max_avg == 5.0)
    if truth:
        expl = f"Both finance and operations have the highest average projects ({max_avg})."
    else:
        expl = f"Finance avg {fin_avg}, Operations avg {ops_avg}, max avg {max_avg}. Expected both =5.0."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The employee with the shortest tenure (1.5 years) works in HR and has a performance rating of 4.4."""
    min_exp = df["years_experience"].min()
    rows = df[df["years_experience"] == min_exp]
    condition = (min_exp == 1.5) and (rows["department"] == "hr").all() and (rows["performance_rating"] == 4.4).all()
    truth = condition
    if truth:
        expl = f"Shortest tenure is 1.5 years, employee(s) in HR with rating 4.4."
    else:
        expl = f"Shortest tenure is {min_exp} years (expected 1.5) or department/rating mismatch."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with 13 remote days have a performance rating of either 4.8 or 4.0."""
    subset = df[df["remote_days_month"] == 13]
    if subset.empty:
        truth = False
        expl = "No employee has 13 remote days."
    else:
        allowed = {4.8, 4.0}
        condition = subset["performance_rating"].isin(allowed)
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} employees with 13 remote days have allowed ratings."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_69.csv")
    # Convert numeric columns safely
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
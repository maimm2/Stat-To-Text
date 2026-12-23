import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All HR employees have at least 5.8 years of experience."""
    hr = df[df["department"] == "HR"]
    condition = hr["years_experience"] >= 5.8
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have ≥5.8 years experience."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate (experience values: {viol['years_experience'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No engineering employee has a performance rating below 3.8."""
    eng = df[df["department"] == "engineering"]
    condition = eng["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating ≥3.8."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There is at least one finance employee whose monthly salary exceeds 7.0 k."""
    fin = df[df["department"] == "finance"]
    truth = (fin["monthly_salary_k"] > 7.0).any()
    if truth:
        cnt = fin[fin["monthly_salary_k"] > 7.0].shape[0]
        expl = f"{cnt} finance employee(s) earn >7.0 k."
    else:
        expl = "No finance employee earns >7.0 k."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most employees work remotely at least 10 days per month."""
    total = len(df)
    cnt = (df["remote_days_month"] >= 10).sum()
    truth = cnt > total / 2
    expl = f"{cnt}/{total} employees work remotely ≥10 days."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Every employee with a performance rating of 4.6 or higher earns a monthly salary of at least 7.3 k."""
    subset = df[df["performance_rating"] >= 4.6]
    condition = subset["monthly_salary_k"] >= 7.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying employees earn ≥7.3 k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (salaries: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The highest‑paid employee (10.1 k) works in HR and has a performance rating of 4.6."""
    max_salary = df["monthly_salary_k"].max()
    highest = df[df["monthly_salary_k"] == max_salary]
    truth = (max_salary == 10.1) and (highest["department"] == "HR").all() and (highest["performance_rating"] == 4.6).all()
    if truth:
        expl = f"Highest salary is 10.1 k, employee(s) in HR with rating 4.6."
    else:
        expl = f"Highest salary = {max_salary} k; conditions not all met."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. At least one finance employee is assigned to six active projects."""
    fin = df[df["department"] == "finance"]
    truth = (fin["projects_active"] == 6).any()
    if truth:
        cnt = fin[fin["projects_active"] == 6].shape[0]
        expl = f"{cnt} finance employee(s) have 6 active projects."
    else:
        expl = "No finance employee has 6 active projects."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All marketing employees have a performance rating of 4.5 or higher."""
    mkt = df[df["department"] == "marketing"]
    condition = mkt["performance_rating"] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(mkt)} marketing employees meet the rating threshold."
    else:
        viol = mkt[~condition]
        expl = f"{len(viol)} marketing employees violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Among engineers, the staff member with 14 remote days also handles the most projects (six)."""
    eng = df[df["department"] == "engineering"]
    max_projects = eng["projects_active"].max()
    cond_remote = eng["remote_days_month"] == 14
    subset = eng[cond_remote]
    truth = not subset.empty and (subset["projects_active"] == 6).all() and (max_projects == 6)
    if truth:
        expl = f"Engineer(s) with 14 remote days have 6 projects, which is the max among engineers."
    else:
        if subset.empty:
            expl = "No engineer has exactly 14 remote days."
        else:
            viol = subset[subset["projects_active"] != 6]
            expl = f"{len(viol)} engineer(s) with 14 remote days do not have 6 projects."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All employees with less than three years of experience have a performance rating of at least 4.2."""
    subset = df[df["years_experience"] < 3]
    condition = subset["performance_rating"] >= 4.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑experience employees meet the rating threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The operations employee is assigned to exactly six active projects."""
    ops = df[df["department"] == "operations"]
    if ops.empty:
        truth = False
        expl = "No operations employee found."
    else:
        condition = ops["projects_active"] == 6
        truth = condition.all()
        if truth:
            expl = f"All {len(ops)} operations employee(s) have exactly 6 active projects."
        else:
            viol = ops[~condition]
            expl = f"{len(viol)} operations employee(s) violate (projects: {viol['projects_active'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There is at least one employee who works remotely exactly nine days per month."""
    truth = (df["remote_days_month"] == 9).any()
    if truth:
        cnt = df[df["remote_days_month"] == 9].shape[0]
        expl = f"{cnt} employee(s) work remotely exactly 9 days."
    else:
        expl = "No employee works remotely exactly 9 days."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Every employee earning more than 9 k per month has a performance rating of at least 4.0."""
    subset = df[df["monthly_salary_k"] > 9.0]
    condition = subset["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑salary employees meet the rating threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. HR employees have the highest average performance rating of all departments."""
    avg_by_dept = df.groupby("department")["performance_rating"].mean()
    hr_avg = avg_by_dept.get("HR", float("-inf"))
    max_avg = avg_by_dept.max()
    truth = hr_avg == max_avg and (list(avg_by_dept[avg_by_dept == max_avg].index) == ["HR"])
    if truth:
        expl = f"HR average rating {hr_avg:.2f} is the highest."
    else:
        expl = f"HR average {hr_avg:.2f} vs highest {max_avg:.2f}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. More employees have a performance rating of 4.4 than have a rating of 3.9."""
    cnt_44 = (df["performance_rating"] == 4.4).sum()
    cnt_39 = (df["performance_rating"] == 3.9).sum()
    truth = cnt_44 > cnt_39
    expl = f"{cnt_44} employees rating 4.4 vs {cnt_39} rating 3.9."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees with six active projects have at least six remote days per month."""
    subset = df[df["projects_active"] == 6]
    condition = subset["remote_days_month"] >= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with 6 projects have ≥6 remote days."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (remote days: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No finance employee earns a monthly salary above 8 k."""
    fin = df[df["department"] == "finance"]
    truth = (fin["monthly_salary_k"] <= 8.0).all()
    if truth:
        expl = f"All {len(fin)} finance employees earn ≤8 k."
    else:
        viol = fin[fin["monthly_salary_k"] > 8.0]
        expl = f"{len(viol)} finance employees violate (salaries: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The employee with the lowest performance rating (3.8) works in engineering and has 14 remote days."""
    min_rating = df["performance_rating"].min()
    lowest = df[df["performance_rating"] == min_rating]
    truth = (min_rating == 3.8) and (lowest["department"] == "engineering").all() and (lowest["remote_days_month"] == 14).all()
    if truth:
        expl = f"Lowest rating is 3.8, employee(s) in engineering with 14 remote days."
    else:
        expl = f"Lowest rating = {min_rating}; conditions not fully met."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Four of the five departments have at least one employee with a performance rating of 4.6 or higher."""
    depts = df["department"].unique()
    depts_with_high = df[df["performance_rating"] >= 4.6]["department"].unique()
    truth = len(depts_with_high) == 4 and len(depts) == 5
    if truth:
        expl = f"Departments with ≥4.6 rating: {list(depts_with_high)} (4 out of 5)."
    else:
        expl = f"{len(depts_with_high)} departments have ≥4.6 rating; total departments = {len(depts)}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Employees with more than ten years of experience earn monthly salaries between 5.5 k and 10.1 k."""
    subset = df[df["years_experience"] > 10]
    condition = subset["monthly_salary_k"].between(5.5, 10.1, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} experienced employees earn within the range."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees violate (salaries: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_79.csv")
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
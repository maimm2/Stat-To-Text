import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All engineering employees have a performance rating of at least 4.0."""
    eng = df[df["department"] == "engineering"]
    condition = eng["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating >= 4.0."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No finance employee earns less than 5.5k per month."""
    fin = df[df["department"] == "finance"]
    condition = fin["monthly_salary_k"] >= 5.5
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees earn >= 5.5k."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employees earn less (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees (14 out of 15) have a performance rating of 4.0 or higher."""
    total = len(df)
    high = (df["performance_rating"] >= 4.0).sum()
    truth = total >= 15 and high >= 14
    expl = f"{high} out of {total} employees have rating >= 4.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one operations employee with exactly 12 remote days per month."""
    cond = (df["department"] == "operations") & (df["remote_days_month"] == 12)
    exists = cond.any()
    truth = bool(exists)
    expl = "Found such an employee." if truth else "No matching employee found."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an employee has more than 5 projects active, then they are in either operations or engineering."""
    high_proj = df[df["projects_active"] > 5]
    condition = high_proj["department"].isin(["operations", "engineering"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_proj)} employees with >5 projects are in allowed departments."
    else:
        viol = high_proj[~condition]
        expl = f"{len(viol)} employees violate (departments: {', '.join(viol['department'].tolist())})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All HR employees have a performance rating of at most 4.1."""
    hr = df[df["department"] == "HR"]
    condition = hr["performance_rating"] <= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have rating <= 4.1."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The highest monthly salary (10.7k) is earned by employees in both operations and finance."""
    max_salary = df["monthly_salary_k"].max()
    truth = max_salary == 10.7
    if truth:
        holders = df[df["monthly_salary_k"] == max_salary]
        depts = set(holders["department"])
        truth = {"operations", "finance"}.issubset(depts)
        expl = f"Max salary 10.7k held by departments {depts}."
    else:
        expl = f"Maximum salary is {max_salary}k, not 10.7k."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No employee with less than 2 years of experience has a performance rating below 4.0."""
    young = df[df["years_experience"] < 2]
    condition = young["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} employees with <2 years have rating >= 4.0."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee's monthly salary is 5.0k, then they work in operations and have 1.5 years of experience."""
    sal5 = df[df["monthly_salary_k"] == 5.0]
    condition = (sal5["department"] == "operations") & (sal5["years_experience"] == 1.5)
    truth = condition.all()
    if truth:
        expl = f"All {len(sal5)} employees with 5.0k salary meet both conditions."
    else:
        viol = sal5[~condition]
        expl = f"{len(viol)} violate (dept/exp: {list(zip(viol['department'], viol['years_experience']))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The average years of experience for engineering employees is greater than 6 years."""
    eng = df[df["department"] == "engineering"]
    avg_exp = eng["years_experience"].mean()
    truth = avg_exp > 6
    expl = f"Average experience = {avg_exp:.2f} years."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one finance employee with exactly 5 projects active."""
    cond = (df["department"] == "finance") & (df["projects_active"] == 5)
    truth = cond.any()
    expl = "Found such an employee." if truth else "No matching finance employee."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All employees with a performance rating of 4.7 are in operations."""
    rating47 = df[df["performance_rating"] == 4.7]
    condition = rating47["department"] == "operations"
    truth = condition.all()
    if truth:
        expl = f"All {len(rating47)} employees with rating 4.7 are in operations."
    else:
        viol = rating47[~condition]
        expl = f"{len(viol)} violate (departments: {', '.join(viol['department'].tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No HR employee has a monthly salary above 10.2k."""
    hr = df[df["department"] == "HR"]
    condition = hr["monthly_salary_k"] <= 10.2
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees earn <= 10.2k."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees exceed (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_13_alt(df: pd.DataFrame):
    return stmt_13(df)  # placeholder for naming consistency

def stmt_14(df: pd.DataFrame):
    """14. All engineering employees have a monthly salary of at most 10.1k."""
    eng = df[df["department"] == "engineering"]
    condition = eng["monthly_salary_k"] <= 10.1
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees earn <= 10.1k."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} violate (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The employee with the highest performance rating (4.7) also has the lowest monthly salary among operations employees."""
    max_rating = df["performance_rating"].max()
    top = df[df["performance_rating"] == max_rating]
    condition_dept = (top["department"] == "operations").all()
    ops = df[df["department"] == "operations"]
    min_ops_salary = ops["monthly_salary_k"].min()
    condition_salary = (top["monthly_salary_k"] == min_ops_salary).all()
    truth = condition_dept and condition_salary
    expl = f"Max rating = {max_rating}, top employee dept ok: {condition_dept}, salary = {top['monthly_salary_k'].iloc[0] if not top.empty else 'N/A'}, min ops salary = {min_ops_salary}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee with exactly 6 active projects and a performance rating of 4.4."""
    cond = (df["projects_active"] == 6) & (df["performance_rating"] == 4.4)
    truth = cond.any()
    expl = "Found such an employee." if truth else "No matching employee."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Employees with remote days 14 have a monthly salary of 5.5k."""
    rd14 = df[df["remote_days_month"] == 14]
    condition = rd14["monthly_salary_k"] == 5.5
    truth = condition.all()
    if truth:
        expl = f"All {len(rd14)} employees with 14 remote days earn 5.5k."
    else:
        viol = rd14[~condition]
        expl = f"{len(viol)} violate (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee works in finance, then their performance rating is at least 4.0."""
    fin = df[df["department"] == "finance"]
    condition = fin["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees have rating >= 4.0."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The average monthly salary for finance employees exceeds 7k."""
    fin = df[df["department"] == "finance"]
    avg_sal = fin["monthly_salary_k"].mean()
    truth = avg_sal > 7.0
    expl = f"Average finance salary = {avg_sal:.2f}k."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All HR employees have remote days of at least 10 per month."""
    hr = df[df["department"] == "HR"]
    condition = hr["remote_days_month"] >= 10
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have remote days >= 10."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} violate (remote days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_19.csv")
    # Convert numeric columns safely
    for col in ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]:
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
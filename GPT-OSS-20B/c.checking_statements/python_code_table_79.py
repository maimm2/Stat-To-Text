import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All HR employees earn a monthly salary between 6.0k and 10.1k."""
    hr = df[df["department"] == "HR"]
    cond = hr["monthly_salary_k"].between(6.0, 10.1, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(hr)} HR employees have salaries between 6.0k and 10.1k."
    else:
        viol = hr[~cond]
        expl = f"{len(viol)} HR employees violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All finance employees earn a monthly salary no higher than 7.9k."""
    fin = df[df["department"] == "Finance"]
    cond = fin["monthly_salary_k"] <= 7.9
    truth = cond.all()
    if truth:
        expl = f"All {len(fin)} finance employees have salaries <= 7.9k."
    else:
        viol = fin[~cond]
        expl = f"{len(viol)} finance employees violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All engineering employees earn a monthly salary of at least 6.7k."""
    eng = df[df["department"] == "Engineering"]
    cond = eng["monthly_salary_k"] >= 6.7
    truth = cond.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have salaries >= 6.7k."
    else:
        viol = eng[~cond]
        expl = f"{len(viol)} engineering employees violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The highest monthly salary in the table is 10.1k, earned by an HR employee."""
    max_salary = df["monthly_salary_k"].max()
    cond_salary = round(max_salary, 2) == 10.1
    cond_emp = df[df["monthly_salary_k"] == max_salary]["department"].eq("HR").all()
    truth = cond_salary and cond_emp
    if truth:
        expl = f"Maximum salary is 10.1k and all employees with that salary are HR."
    else:
        if not cond_salary:
            expl = f"Maximum salary is {max_salary}k, not 10.1k."
        else:
            emp_ids = df[df["monthly_salary_k"] == max_salary]["employee_id"].tolist()
            expl = f"Employees with max salary {max_salary}k are not all HR (ids: {', '.join(map(str, emp_ids))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The lowest monthly salary in the table is 5.5k, earned by a finance employee."""
    min_salary = df["monthly_salary_k"].min()
    cond_salary = round(min_salary, 2) == 5.5
    cond_emp = df[df["monthly_salary_k"] == min_salary]["department"].eq("Finance").all()
    truth = cond_salary and cond_emp
    if truth:
        expl = f"Minimum salary is 5.5k and all employees with that salary are Finance."
    else:
        if not cond_salary:
            expl = f"Minimum salary is {min_salary}k, not 5.5k."
        else:
            emp_ids = df[df["monthly_salary_k"] == min_salary]["employee_id"].tolist()
            expl = f"Employees with min salary {min_salary}k are not all Finance (ids: {', '.join(map(str, emp_ids))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with more than five projects have a performance rating of at least 3.8."""
    high_proj = df[df["projects_active"] > 5]
    cond = high_proj["performance_rating"] >= 3.8
    truth = cond.all()
    if truth:
        expl = f"All {len(high_proj)} employees with >5 projects have rating >= 3.8."
    else:
        viol = high_proj[~cond]
        expl = f"{len(viol)} employees with >5 projects violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All employees with less than three years of experience have a performance rating of at least 3.9."""
    low_exp = df[df["years_experience"] < 3]
    cond = low_exp["performance_rating"] >= 3.9
    truth = cond.all()
    if truth:
        expl = f"All {len(low_exp)} employees with <3 years experience have rating >= 3.9."
    else:
        viol = low_exp[~cond]
        expl = f"{len(viol)} employees with <3 years experience violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Four employees have a performance rating of 4.6 or higher."""
    count = df[df["performance_rating"] >= 4.6].shape[0]
    truth = count == 4
    if truth:
        expl = f"There are exactly 4 employees with rating >= 4.6."
    else:
        expl = f"There are {count} employees with rating >= 4.6."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Exactly one employee has a performance rating of 4.0."""
    count = df[df["performance_rating"] == 4.0].shape[0]
    truth = count == 1
    if truth:
        expl = f"There is exactly 1 employee with rating 4.0."
    else:
        expl = f"There are {count} employees with rating 4.0."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Six employees work more than ten remote days per month."""
    count = df[df["remote_days_month"] > 10].shape[0]
    truth = count == 6
    if truth:
        expl = f"There are exactly 6 employees with >10 remote days."
    else:
        expl = f"There are {count} employees with >10 remote days."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Five employees work fewer than ten remote days per month."""
    count = df[df["remote_days_month"] < 10].shape[0]
    truth = count == 5
    if truth:
        expl = f"There are exactly 5 employees with <10 remote days."
    else:
        expl = f"There are {count} employees with <10 remote days."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Four employees are assigned five projects."""
    count = df[df["projects_active"] == 5].shape[0]
    truth = count == 4
    if truth:
        expl = f"There are exactly 4 employees with 5 projects."
    else:
        expl = f"There are {count} employees with 5 projects."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The maximum number of remote days in a month is 14, achieved by three employees."""
    max_remote = df["remote_days_month"].max()
    count = df[df["remote_days_month"] == max_remote].shape[0]
    truth = (max_remote == 14) and (count == 3)
    if truth:
        expl = f"Maximum remote days is 14, achieved by 3 employees."
    else:
        if max_remote != 14:
            expl = f"Maximum remote days is {max_remote}, not 14."
        else:
            expl = f"Maximum remote days is 14 but achieved by {count} employees."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The minimum number of remote days in a month is 6, achieved by two employees."""
    min_remote = df["remote_days_month"].min()
    count = df[df["remote_days_month"] == min_remote].shape[0]
    truth = (min_remote == 6) and (count == 2)
    if truth:
        expl = f"Minimum remote days is 6, achieved by 2 employees."
    else:
        if min_remote != 6:
            expl = f"Minimum remote days is {min_remote}, not 6."
        else:
            expl = f"Minimum remote days is 6 but achieved by {count} employees."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Two employees have more than eleven years of experience."""
    count = df[df["years_experience"] > 11].shape[0]
    truth = count == 2
    if truth:
        expl = f"There are exactly 2 employees with >11 years experience."
    else:
        expl = f"There are {count} employees with >11 years experience."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Two employees have experience between three and five years."""
    count = df[(df["years_experience"] > 3) & (df["years_experience"] < 5)].shape[0]
    truth = count == 2
    if truth:
        expl = f"There are exactly 2 employees with experience between 3 and 5 years."
    else:
        expl = f"There are {count} employees with experience between 3 and 5 years."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Two employees have experience between five and seven years."""
    count = df[(df["years_experience"] > 5) & (df["years_experience"] < 7)].shape[0]
    truth = count == 2
    if truth:
        expl = f"There are exactly 2 employees with experience between 5 and 7 years."
    else:
        expl = f"There are {count} employees with experience between 5 and 7 years."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Two employees have experience between eleven and thirteen years."""
    count = df[(df["years_experience"] > 11) & (df["years_experience"] < 13)].shape[0]
    truth = count == 2
    if truth:
        expl = f"There are exactly 2 employees with experience between 11 and 13 years."
    else:
        expl = f"There are {count} employees with experience between 11 and 13 years."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with a salary above 8k work at most fourteen remote days per month."""
    high_salary = df[df["monthly_salary_k"] > 8]
    cond = high_salary["remote_days_month"] <= 14
    truth = cond.all()
    if truth:
        expl = f"All {len(high_salary)} employees with salary >8k have <=14 remote days."
    else:
        viol = high_salary[~cond]
        expl = f"{len(viol)} employees with salary >8k violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with a salary above 8k have at least four projects active."""
    high_salary = df[df["monthly_salary_k"] > 8]
    cond = high_salary["projects_active"] >= 4
    truth = cond.all()
    if truth:
        expl = f"All {len(high_salary)} employees with salary >8k have >=4 projects."
    else:
        viol = high_salary[~cond]
        expl = f"{len(viol)} employees with salary >8k violate the rule (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_79.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["employee_id", "department"]:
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
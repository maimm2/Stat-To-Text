import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. The maximum monthly salary in the table is 10.7k, earned by employees E019008 and E019012."""
    max_salary = df["monthly_salary_k"].max()
    employees = df[df["monthly_salary_k"] == max_salary]["employee_id"].tolist()
    truth = (abs(max_salary - 10.7) < 1e-6) and set(employees) == {"E019008", "E019012"}
    if truth:
        expl = f"Max salary is {max_salary}k and only {employees} earn it."
    else:
        expl = f"Max salary is {max_salary}k earned by {employees}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. The minimum monthly salary is 5.0k, earned by employee E019010."""
    min_salary = df["monthly_salary_k"].min()
    employees = df[df["monthly_salary_k"] == min_salary]["employee_id"].tolist()
    truth = (abs(min_salary - 5.0) < 1e-6) and set(employees) == {"E019010"}
    if truth:
        expl = f"Min salary is {min_salary}k and only {employees} earn it."
    else:
        expl = f"Min salary is {min_salary}k earned by {employees}."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The employee with the most years of experience is E019009 with 11.8 years."""
    max_exp = df["years_experience"].max()
    employees = df[df["years_experience"] == max_exp]["employee_id"].tolist()
    truth = (abs(max_exp - 11.8) < 1e-6) and set(employees) == {"E019009"}
    if truth:
        expl = f"Max experience is {max_exp} years and only {employees} have it."
    else:
        expl = f"Max experience is {max_exp} years earned by {employees}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The employee with the least years of experience is E019010 with 1.5 years."""
    min_exp = df["years_experience"].min()
    employees = df[df["years_experience"] == min_exp]["employee_id"].tolist()
    truth = (abs(min_exp - 1.5) < 1e-6) and set(employees) == {"E019010"}
    if truth:
        expl = f"Min experience is {min_exp} years and only {employees} have it."
    else:
        expl = f"Min experience is {min_exp} years earned by {employees}."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Three employees (E019003, E019007, E019015) each have 6 active projects, the maximum in the table."""
    max_proj = df["projects_active"].max()
    employees = df[df["projects_active"] == max_proj]["employee_id"].tolist()
    truth = (max_proj == 6) and set(employees) == {"E019003", "E019007", "E019015"}
    if truth:
        expl = f"Max projects is {max_proj} and only {employees} have it."
    else:
        expl = f"Max projects is {max_proj} earned by {employees}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Only employee E019002 has 2 active projects, the minimum."""
    min_proj = df["projects_active"].min()
    employees = df[df["projects_active"] == min_proj]["employee_id"].tolist()
    truth = (min_proj == 2) and set(employees) == {"E019002"}
    if truth:
        expl = f"Min projects is {min_proj} and only {employees} have it."
    else:
        expl = f"Min projects is {min_proj} earned by {employees}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The highest performance rating is 4.7, achieved by employee E019010."""
    max_perf = df["performance_rating"].max()
    employees = df[df["performance_rating"] == max_perf]["employee_id"].tolist()
    truth = (abs(max_perf - 4.7) < 1e-6) and set(employees) == {"E019010"}
    if truth:
        expl = f"Max rating is {max_perf} and only {employees} have it."
    else:
        expl = f"Max rating is {max_perf} earned by {employees}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Three employees (E019004, E019007, E019014) share the lowest performance rating of 4.0."""
    min_perf = df["performance_rating"].min()
    employees = df[df["performance_rating"] == min_perf]["employee_id"].tolist()
    truth = (abs(min_perf - 4.0) < 1e-6) and set(employees) == {"E019004", "E019007", "E019014"}
    if truth:
        expl = f"Min rating is {min_perf} and only {employees} have it."
    else:
        expl = f"Min rating is {min_perf} earned by {employees}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The maximum number of remote days per month is 14, for employee E019014."""
    max_remote = df["remote_days_month"].max()
    employees = df[df["remote_days_month"] == max_remote]["employee_id"].tolist()
    truth = (max_remote == 14) and set(employees) == {"E019014"}
    if truth:
        expl = f"Max remote days is {max_remote} and only {employees} have it."
    else:
        expl = f"Max remote days is {max_remote} earned by {employees}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Four employees (E019003, E019004, E019013, E019015) each have 4 remote days, the minimum."""
    min_remote = df["remote_days_month"].min()
    employees = df[df["remote_days_month"] == min_remote]["employee_id"].tolist()
    truth = (min_remote == 4) and set(employees) == {"E019003", "E019004", "E019013", "E019015"}
    if truth:
        expl = f"Min remote days is {min_remote} and only {employees} have it."
    else:
        expl = f"Min remote days is {min_remote} earned by {employees}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Operations has the largest number of employees (6), followed by engineering (4), finance (3), and HR (2)."""
    counts = df["department"].value_counts().to_dict()
    truth = (counts.get("Operations",0) == 6 and
             counts.get("Engineering",0) == 4 and
             counts.get("Finance",0) == 3 and
             counts.get("HR",0) == 2 and
             len(counts) == 4)
    if truth:
        expl = f"Counts: {counts}"
    else:
        expl = f"Counts: {counts}"
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Finance employees earn the highest average monthly salary (9.1k), followed by HR (8.45k), engineering (8.05k), and operations (7.7k)."""
    avg_salary = df.groupby("department")["monthly_salary_k"].mean().round(2).to_dict()
    expected = {"Finance":9.10,"HR":8.45,"Engineering":8.05,"Operations":7.70}
    truth = all(abs(avg_salary.get(dep,0)-exp) < 0.01 for dep,exp in expected.items())
    if truth:
        expl = f"Avg salaries: {avg_salary}"
    else:
        expl = f"Avg salaries: {avg_salary}"
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Engineering employees have the highest average experience (6.48 years), followed by operations (6.4), finance (4.8), and HR (4.7)."""
    avg_exp = df.groupby("department")["years_experience"].mean().round(2).to_dict()
    expected = {"Engineering":6.48,"Operations":6.40,"Finance":4.80,"HR":4.70}
    truth = all(abs(avg_exp.get(dep,0)-exp) < 0.01 for dep,exp in expected.items())
    if truth:
        expl = f"Avg experience: {avg_exp}"
    else:
        expl = f"Avg experience: {avg_exp}"
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees who work more than ten remote days per month have a performance rating of at least 4.0."""
    subset = df[df["remote_days_month"] > 10]
    truth = (subset["performance_rating"] >= 4.0).all()
    if truth:
        expl = f"All {len(subset)} employees with >10 remote days meet the rating."
    else:
        viol = subset[subset["performance_rating"] < 4.0]
        expl = f"{len(viol)} employees violate: {viol[['employee_id','performance_rating']].to_dict(orient='records')}"
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a monthly salary above 10k have a performance rating of at least 4.0."""
    subset = df[df["monthly_salary_k"] > 10]
    truth = (subset["performance_rating"] >= 4.0).all()
    if truth:
        expl = f"All {len(subset)} employees with >10k salary meet the rating."
    else:
        viol = subset[subset["performance_rating"] < 4.0]
        expl = f"{len(viol)} employees violate: {viol[['employee_id','performance_rating']].to_dict(orient='records')}"
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees earning less than 6k per month work at least 4 remote days per month."""
    subset = df[df["monthly_salary_k"] < 6]
    truth = (subset["remote_days_month"] >= 4).all()
    if truth:
        expl = f"All {len(subset)} employees with <6k salary have >=4 remote days."
    else:
        viol = subset[subset["remote_days_month"] < 4]
        expl = f"{len(viol)} employees violate: {viol[['employee_id','remote_days_month']].to_dict(orient='records')}"
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All employees with more than five active projects have a performance rating of 4.4 or lower."""
    subset = df[df["projects_active"] > 5]
    truth = (subset["performance_rating"] <= 4.4).all()
    if truth:
        expl = f"All {len(subset)} employees with >5 projects have rating <=4.4."
    else:
        viol = subset[subset["performance_rating"] > 4.4]
        expl = f"{len(viol)} employees violate: {viol[['employee_id','performance_rating']].to_dict(orient='records')}"
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Five employees work more than ten remote days per month."""
    count = df[df["remote_days_month"] > 10].shape[0]
    truth = (count == 5)
    if truth:
        expl = f"Count is {count}."
    else:
        expl = f"Count is {count}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Seven employees earn more than 9k per month."""
    count = df[df["monthly_salary_k"] > 9].shape[0]
    truth = (count == 7)
    if truth:
        expl = f"Count is {count}."
    else:
        expl = f"Count is {count}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Only one employee has less than 2 years of experience."""
    count = df[df["years_experience"] < 2].shape[0]
    truth = (count == 1)
    if truth:
        expl = f"Count is {count}."
    else:
        expl = f"Count is {count}."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_19.csv")
    # Convert numeric columns
    for col in ["years_experience","monthly_salary_k","projects_active","performance_rating","remote_days_month"]:
        df[col] = pd.to_numeric(df[col], errors='coerce')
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
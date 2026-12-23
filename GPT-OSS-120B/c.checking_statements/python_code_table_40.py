import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_bool(series: pd.Series) -> pd.Series:
    true_vals = {"true", "1", "yes", "y", "t"}
    return series.astype(str).str.lower().isin(true_vals)

def stmt_1(df: pd.DataFrame):
    """1. All students with a test score of 95 or higher have an attendance rate above 90%."""
    subset = df[df["test_score"] >= 95]
    condition = subset["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying students have attendance >90%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance rates: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No student with an attendance rate below 87% has a test score above 90."""
    subset = df[df["attendance_rate"] < 87]
    condition = subset["test_score"] <= 90
    truth = condition.all()
    if truth:
        expl = f"No student in the {len(subset)} low‑attendance group exceeds 90."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (test scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one student who is a club member and has a test score of 95 or higher."""
    subset = df[(df["club_member"]) & (df["test_score"] >= 95)]
    truth = not subset.empty
    expl = f"{len(subset)} qualifying student(s) found." if truth else "No qualifying student found."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most students have an attendance rate of at least 90%."""
    total = len(df)
    count = (df["attendance_rate"] >= 90).sum()
    truth = count > total / 2
    expl = f"{count}/{total} students ({count/total:.1%}) have attendance ≥90%."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All grade 12 students have study hours of at least 2.5 hours per week."""
    subset = df[df["grade_level"] == 12]
    condition = subset["study_hours_week"] >= 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑12 students meet the threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑12 students violate (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student studies more than 10 hours per week, then they have a test score below 70."""
    subset = df[df["study_hours_week"] > 10]
    condition = subset["test_score"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} heavy‑study students score <70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Students with attendance rate above 95% have study hours of at most 10."""
    subset = df[df["attendance_rate"] > 95]
    condition = subset["study_hours_week"] <= 10
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students study ≤10 hrs."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The average test score of club members is higher than that of non‑club members."""
    club = df[df["club_member"]]["test_score"]
    non = df[~df["club_member"]]["test_score"]
    if club.empty or non.empty:
        truth = False
        expl = "One of the groups is empty; cannot compare averages."
    else:
        truth = club.mean() > non.mean()
        expl = f"Club avg={club.mean():.2f}, Non‑club avg={non.mean():.2f}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one grade 10 student with an attendance rate below 92%."""
    subset = df[(df["grade_level"] == 10) & (df["attendance_rate"] < 92)]
    truth = not subset.empty
    expl = f"{len(subset)} qualifying student(s) found." if truth else "No qualifying student found."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No grade 9 student has a test score above 98."""
    subset = df[df["grade_level"] == 9]
    condition = subset["test_score"] <= 98
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students score ≤98."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑9 students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students who are club members have attendance rates above 89%."""
    subset = df[df["club_member"]]
    condition = subset["attendance_rate"] > 89
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} club members have attendance >89%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} club members violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most students who study fewer than 4 hours per week have attendance rates above 90%."""
    subset = df[df["study_hours_week"] < 4]
    total = len(subset)
    if total == 0:
        truth = False
        expl = "No students study <4 hrs; cannot satisfy 'most'."
    else:
        count = (subset["attendance_rate"] > 90).sum()
        truth = count > total / 2
        expl = f"{count}/{total} ({count/total:.1%}) have attendance >90%."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a student’s test score is below 70, then their attendance rate is below 90."""
    subset = df[df["test_score"] < 70]
    condition = subset["attendance_rate"] < 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑score students have attendance <90%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All students with study hours of exactly 7.1 have test scores above 85."""
    subset = df[df["study_hours_week"] == 7.1]
    condition = subset["test_score"] > 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with 7.1 hrs score >85."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one student with the highest attendance rate of 98.9%."""
    max_att = df["attendance_rate"].max()
    truth = max_att == 98.9 and not df[df["attendance_rate"] == max_att].empty
    if truth:
        expl = f"Maximum attendance is 98.9% and present."
    else:
        expl = f"Maximum attendance is {max_att}%, not 98.9%."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No student in grade 11 has study hours exceeding 6.0."""
    subset = df[df["grade_level"] == 11]
    condition = subset["study_hours_week"] <= 6.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑11 students study ≤6.0 hrs."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑11 students violate (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most club members have test scores of 80 or higher."""
    club = df[df["club_member"]]
    total = len(club)
    if total == 0:
        truth = False
        expl = "No club members in data."
    else:
        count = (club["test_score"] >= 80).sum()
        truth = count > total / 2
        expl = f"{count}/{total} ({count/total:.1%}) have scores ≥80."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All students with attendance rate between 95 and 96 inclusive have study hours of 5.3 or less."""
    subset = df[df["attendance_rate"].between(95, 96, inclusive="both")]
    condition = subset["study_hours_week"] <= 5.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying students study ≤5.3 hrs."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a student is in grade 12, then their test score is at most 92."""
    subset = df[df["grade_level"] == 12]
    condition = subset["test_score"] <= 92
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑12 students score ≤92."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑12 students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one student who is not a club member and has an attendance rate above 95%."""
    subset = df[(~df["club_member"]) & (df["attendance_rate"] > 95)]
    truth = not subset.empty
    expl = f"{len(subset)} qualifying student(s) found." if truth else "No qualifying student found."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_40.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize club_member to boolean
    if df["club_member"].dtype != bool:
        df["club_member"] = normalize_bool(df["club_member"])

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
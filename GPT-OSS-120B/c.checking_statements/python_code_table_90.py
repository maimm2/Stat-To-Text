import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_bool(series: pd.Series) -> pd.Series:
    """Convert various truthy strings to boolean."""
    return series.astype(str).str.lower().isin(["true", "yes", "1", "y", "t"])

def stmt_1(df: pd.DataFrame):
    """1. All 12th‑grade students who are club members have an attendance rate of at least 85 %."""
    subset = df[(df["grade_level"] == 12) & (df["club_member"])]
    condition = subset["attendance_rate"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying students meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one 9th‑grade student with a test score above 70."""
    condition = (df["grade_level"] == 9) & (df["test_score"] > 70)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} such student(s)."
    else:
        expl = "No 9th‑grade student has a test score above 70."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students (more than half) have an attendance rate above 90 %."""
    total = len(df)
    count = (df["attendance_rate"] > 90).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} students ({count/total:.1%}) have attendance > 90%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student who studies less than 3 hours per week has a test score above 80."""
    subset = df[df["study_hours_week"] < 3]
    viol = subset[subset["test_score"] > 80]
    truth = viol.empty
    if truth:
        expl = f"No student with <3 study hours exceeds a test score of 80."
    else:
        expl = f"{len(viol)} student(s) violate (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is a club member, then their attendance rate is at least 84.8 %."""
    subset = df[df["club_member"]]
    condition = subset["attendance_rate"] >= 84.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} club members meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} club member(s) violate (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student’s test score is 92 or higher, then they study at least 6.0 hours per week."""
    subset = df[df["test_score"] >= 92]
    condition = subset["study_hours_week"] >= 6.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑scoring students study ≥6.0 hours."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a student is in grade 10, then their attendance rate is at least 84.8 %."""
    subset = df[df["grade_level"] == 10]
    condition = subset["attendance_rate"] >= 84.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 10th‑graders meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 10th‑grader(s) violate (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a student is not a club member, then their weekly study hours are at most 9.5."""
    subset = df[~df["club_member"]]
    condition = subset["study_hours_week"] <= 9.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} non‑club members study ≤9.5 hours."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} non‑club member(s) violate (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All students with a grade level of 11 have test scores of at least 83."""
    subset = df[df["grade_level"] == 11]
    condition = subset["test_score"] >= 83
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 11th‑graders have test scores ≥83."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 11th‑grader(s) violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one student who studies more than 10 hours per week and is a club member."""
    condition = (df["study_hours_week"] > 10) & (df["club_member"])
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} student(s) meeting both criteria."
    else:
        expl = "No student both studies >10 hours and is a club member."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one club member whose test score is exactly 62."""
    condition = (df["club_member"]) & (df["test_score"] == 62)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} club member(s) with score 62."
    else:
        expl = "No club member has a test score of exactly 62."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No student with study hours below 4 has a test score above 80."""
    subset = df[df["study_hours_week"] < 4]
    viol = subset[subset["test_score"] > 80]
    truth = viol.empty
    if truth:
        expl = "No student with <4 study hours exceeds a test score of 80."
    else:
        expl = f"{len(viol)} student(s) violate (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All students who have a test score of 62 are club members."""
    subset = df[df["test_score"] == 62]
    condition = subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with score 62 are club members."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) with score 62 are not club members (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All 12th‑grade students with attendance above 95 % are club members."""
    subset = df[(df["grade_level"] == 12) & (df["attendance_rate"] > 95)]
    condition = subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying 12th‑graders are club members."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most non‑club members have attendance rates above 90 %."""
    subset = df[~df["club_member"]]
    total = len(subset)
    count = (subset["attendance_rate"] > 90).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} non‑club members ({count/total:.1%}) have attendance >90%."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student’s attendance rate is above 96 %, then they are a club member."""
    subset = df[df["attendance_rate"] > 96]
    condition = subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students are club members."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students who study between 6 and 7 hours per week have attendance rates of at least 85 %."""
    subset = df[df["study_hours_week"].between(6, 7, inclusive="both")]
    condition = subset["attendance_rate"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students in the 6‑7 hour range meet attendance ≥85%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No 10th‑grade student has a test score below 64."""
    subset = df[df["grade_level"] == 10]
    viol = subset[subset["test_score"] < 64]
    truth = viol.empty
    if truth:
        expl = "All 10th‑graders have test scores ≥64."
    else:
        expl = f"{len(viol)} 10th‑grader(s) violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a student’s study hours are 9.5 or more, then their test score is at least 83."""
    subset = df[df["study_hours_week"] >= 9.5]
    condition = subset["test_score"] >= 83
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with ≥9.5 study hours have scores ≥83."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most club members have attendance rates of at least 86 %."""
    subset = df[df["club_member"]]
    total = len(subset)
    count = (subset["attendance_rate"] >= 86).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} club members ({count/total:.1%}) have attendance ≥86%."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_90.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize club_member to boolean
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
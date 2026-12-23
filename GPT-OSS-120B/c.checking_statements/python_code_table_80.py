import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def _to_bool(series: pd.Series) -> pd.Series:
    """Convert various string representations to boolean."""
    if series.dtype == bool:
        return series
    lowered = series.astype(str).str.lower()
    true_vals = {"true", "1", "yes", "y", "t"}
    return lowered.isin(true_vals)

def stmt_1(df: pd.DataFrame):
    """1. All club members who study more than 9 hours per week have attendance rates above 88%."""
    subset = df[(df["club_member"]) & (df["study_hours_week"] > 9)]
    condition = subset["attendance_rate"] > 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying members satisfy the attendance condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} members violate (attendance rates: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in grade 12 who has a test score below 80."""
    subset = df[(df["grade_level"] == 12) & (df["test_score"] < 80)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} such student(s) (ids: {subset['student_id'].tolist()})."
    else:
        expl = "No grade‑12 student with test_score < 80 found."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have attendance rates above 85%."""
    total = len(df)
    count = (df["attendance_rate"] > 85).sum()
    truth = count / total > 0.5
    expl = f"{count}/{total} ({count/total:.1%}) have attendance >85%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student who studies less than 3 hours per week is a club member."""
    subset = df[df["study_hours_week"] < 3]
    condition = ~subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑study students are non‑members."
    else:
        viol = subset[subset["club_member"]]
        expl = f"{len(viol)} low‑study students are members (ids: {viol['student_id'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is in grade 9, then their test score is either below 75 or above 90."""
    subset = df[df["grade_level"] == 9]
    condition = (subset["test_score"] < 75) | (subset["test_score"] > 90)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students satisfy the score condition."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑9 students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students with attendance rates of at least 95% have test scores of at least 95."""
    subset = df[df["attendance_rate"] >= 95]
    condition = subset["test_score"] >= 95
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students meet the score threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (test scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one student who is not a club member and has a test score of 96."""
    subset = df[(~df["club_member"]) & (df["test_score"] == 96)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} such student(s) (ids: {subset['student_id'].tolist()})."
    else:
        expl = "No non‑member with test_score == 96 found."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most club members study more than 6 hours per week."""
    members = df[df["club_member"]]
    total = len(members)
    if total == 0:
        return False, "No club members in data."
    count = (members["study_hours_week"] > 6).sum()
    truth = count / total > 0.5
    expl = f"{count}/{total} ({count/total:.1%}) of members study >6h."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a student’s test score is below 70, then they are not a club member."""
    subset = df[df["test_score"] < 70]
    condition = ~subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑score students are non‑members."
    else:
        viol = subset[subset["club_member"]]
        expl = f"{len(viol)} low‑score students are members (ids: {viol['student_id'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All grade 10 students have attendance rates above 84%."""
    subset = df[df["grade_level"] == 10]
    condition = subset["attendance_rate"] > 84
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑10 students satisfy attendance >84%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one student who studies exactly 6.5 hours per week and has a test score of 89."""
    subset = df[(df["study_hours_week"] == 6.5) & (df["test_score"] == 89)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} such student(s) (ids: {subset['student_id'].tolist()})."
    else:
        expl = "No student matches the exact study hours and score."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most students who are club members have test scores of at least 80."""
    members = df[df["club_member"]]
    total = len(members)
    if total == 0:
        return False, "No club members in data."
    count = (members["test_score"] >= 80).sum()
    truth = count / total > 0.5
    expl = f"{count}/{total} ({count/total:.1%}) of members have test_score >=80."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a student studies more than 9 hours per week, then their attendance rate is at least 88%."""
    subset = df[df["study_hours_week"] > 9]
    condition = subset["attendance_rate"] >= 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑study students meet attendance >=88%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No grade 11 student has a test score below 80."""
    subset = df[df["grade_level"] == 11]
    condition = subset["test_score"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑11 students have test_score >=80."
    else:
        viol = subset[subset["test_score"] < 80]
        expl = f"{len(viol)} violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All students with attendance rates below 85% are in grade 11."""
    subset = df[df["attendance_rate"] < 85]
    condition = subset["grade_level"] == 11
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑attendance students are grade 11."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (grade levels: {viol['grade_level'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student in grade 12 who is not a club member and has a test score of 89."""
    subset = df[(df["grade_level"] == 12) & (~df["club_member"]) & (df["test_score"] == 89)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} such student(s) (ids: {subset['student_id'].tolist()})."
    else:
        expl = "No matching grade‑12 non‑member with test_score 89 found."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students who have test scores below 70 also have attendance rates above 90%."""
    subset = df[df["test_score"] < 70]
    condition = subset["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑score students have attendance >90%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a student is a club member, then their study hours are at least 5.5."""
    members = df[df["club_member"]]
    condition = members["study_hours_week"] >= 5.5
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} members study >=5.5h."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} violate (study_hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students in grade 9 have attendance rates above 88%."""
    subset = df[df["grade_level"] == 9]
    condition = subset["attendance_rate"] > 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students have attendance >88%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one student who studies exactly 7.7 hours per week and is a club member."""
    subset = df[(df["study_hours_week"] == 7.7) & (df["club_member"])]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} such member(s) (ids: {subset['student_id'].tolist()})."
    else:
        expl = "No member studies exactly 7.7 hours."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_80.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize club_member to boolean
    if "club_member" in df.columns:
        df["club_member"] = _to_bool(df["club_member"])
    else:
        raise KeyError("Column 'club_member' not found in CSV.")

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
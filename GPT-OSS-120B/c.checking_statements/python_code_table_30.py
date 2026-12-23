import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all students with attendance rate of at least 95%, their test score is 79 or lower."""
    subset = df[df["attendance_rate"] >= 95]
    condition = subset["test_score"] <= 79
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with attendance ≥95% have scores ≤79."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No student who studies less than 3 hours per week scored above 80."""
    subset = df[df["study_hours_week"] < 3]
    condition = subset["test_score"] > 80
    viol = subset[condition]
    truth = viol.empty
    if truth:
        expl = "No low‑study student scored above 80."
    else:
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have attendance rates above 85%."""
    total = len(df)
    above = (df["attendance_rate"] > 85).sum()
    truth = above > total / 2
    expl = f"{above} out of {total} students ({above/total:.1%}) have attendance >85%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Every twelfth-grade student studies at least 5.9 hours per week."""
    subset = df[df["grade_level"] == 12]
    condition = subset["study_hours_week"] >= 5.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} twelfth‑graders study ≥5.9 hrs/week."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} twelfth‑grader(s) study less (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There is at least one club member who achieved a test score of 95 or higher."""
    subset = df[df["club_member"]]
    truth = (subset["test_score"] >= 95).any()
    if truth:
        cnt = (subset["test_score"] >= 95).sum()
        expl = f"{cnt} club member(s) scored ≥95."
    else:
        expl = "No club member scored ≥95."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No student who is not a club member has an attendance rate below 85%."""
    subset = df[~df["club_member"]]
    viol = subset[subset["attendance_rate"] < 85]
    truth = viol.empty
    if truth:
        expl = "All non‑club members have attendance ≥85%."
    else:
        expl = f"{len(viol)} non‑club member(s) have attendance <85% (rates: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The only student with a test score of 98 is in grade 11."""
    subset = df[df["test_score"] == 98]
    truth = (len(subset) == 1) and (subset.iloc[0]["grade_level"] == 11)
    if truth:
        expl = "Exactly one student scored 98 and is in grade 11."
    else:
        if len(subset) == 0:
            expl = "No student scored 98."
        elif len(subset) > 1:
            expl = f"{len(subset)} students scored 98."
        else:
            expl = f"The student who scored 98 is in grade {subset.iloc[0]['grade_level']}, not 11."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Any student who studies more than 11 hours per week has an attendance rate of at least 90%."""
    subset = df[df["study_hours_week"] > 11]
    condition = subset["attendance_rate"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying >11 hrs have attendance ≥90%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Every student with attendance exceeding 96% is a club member."""
    subset = df[df["attendance_rate"] > 96]
    condition = subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students are club members."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) with >96% attendance are not club members."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No ninth-grade student scored below 62 on the test."""
    subset = df[df["grade_level"] == 9]
    viol = subset[subset["test_score"] < 62]
    truth = viol.empty
    if truth:
        expl = "All ninth‑graders scored ≥62."
    else:
        expl = f"{len(viol)} ninth‑grader(s) scored below 62 (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The highest test score achieved by a club member is 96."""
    club = df[df["club_member"]]
    if club.empty:
        truth = False
        expl = "No club members in data."
    else:
        max_score = club["test_score"].max()
        truth = max_score == 96
        expl = f"Highest club member score is {max_score}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every student with attendance exceeding 95% studies fewer than 12 hours per week."""
    subset = df[df["attendance_rate"] > 95]
    condition = subset["study_hours_week"] < 12
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with >95% attendance study <12 hrs."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (study hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. At least one tenth-grade student scored below 70."""
    subset = df[(df["grade_level"] == 10) & (df["test_score"] < 70)]
    truth = not subset.empty
    if truth:
        expl = f"{len(subset)} tenth‑grader(s) scored below 70."
    else:
        expl = "No tenth‑grader scored below 70."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The students who scored exactly 65 are in grades 9, 10, and 12."""
    subset = df[df["test_score"] == 65]
    grades = set(subset["grade_level"].unique())
    expected = {9, 10, 12}
    truth = (grades == expected) and (len(subset) > 0)
    if truth:
        expl = f"Students with score 65 are exactly in grades {sorted(grades)}."
    else:
        expl = f"Grades present for score 65: {sorted(grades)}; expected {sorted(expected)}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Every ninth-grade student has an attendance rate of at least 84.2%."""
    subset = df[df["grade_level"] == 9]
    condition = subset["attendance_rate"] >= 84.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} ninth‑graders have attendance ≥84.2%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} ninth‑grader(s) violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Any student who studies more than 10 hours per week has an attendance rate exceeding 85%."""
    subset = df[df["study_hours_week"] > 10]
    condition = subset["attendance_rate"] > 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying >10 hrs have attendance >85%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There is at least one student whose attendance rate is exactly 90.2%."""
    truth = (df["attendance_rate"] == 90.2).any()
    if truth:
        cnt = (df["attendance_rate"] == 90.2).sum()
        expl = f"{cnt} student(s) have attendance exactly 90.2%."
    else:
        expl = "No student has attendance exactly 90.2%."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No club member scored below 62 on the test."""
    club = df[df["club_member"]]
    viol = club[club["test_score"] < 62]
    truth = viol.empty
    if truth:
        expl = "All club members scored ≥62."
    else:
        expl = f"{len(viol)} club member(s) scored below 62 (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The student who studies the fewest hours per week (2.8) achieved a test score of 75."""
    min_hours = df["study_hours_week"].min()
    subset = df[df["study_hours_week"] == min_hours]
    truth = (abs(min_hours - 2.8) < 1e-6) and (subset["test_score"] == 75).all()
    if truth:
        expl = f"The minimum study hours is {min_hours} and those student(s) scored 75."
    else:
        expl = f"Minimum study hours is {min_hours}; expected 2.8 with score 75."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There are more students who are club members than those who are not."""
    club_cnt = df["club_member"].sum()
    non_cnt = len(df) - club_cnt
    truth = club_cnt > non_cnt
    expl = f"Club members: {club_cnt}, non‑members: {non_cnt}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_30.csv")
    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Convert club_member to boolean
    if df["club_member"].dtype == object:
        df["club_member"] = df["club_member"].astype(str).str.lower().map({
            "true": True, "false": False,
            "yes": True, "no": False,
            "1": True, "0": False
        }).fillna(False).astype(bool)
    else:
        df["club_member"] = df["club_member"].astype(bool)

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
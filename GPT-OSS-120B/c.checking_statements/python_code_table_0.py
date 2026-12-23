import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def to_bool(series: pd.Series) -> pd.Series:
    return series.apply(lambda x: str(x).strip().lower() in {"true", "1", "yes", "y"})

def stmt_1(df: pd.DataFrame):
    """1. All club members have an attendance rate of at least 86.4%."""
    club = df[df["club_member"]]
    condition = club["attendance_rate"] >= 86.4
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members meet the attendance threshold."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members fall below 86.4% (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All non-club members study at least 5.8 hours per week."""
    non_club = df[~df["club_member"]]
    condition = non_club["study_hours_week"] >= 5.8
    truth = condition.all()
    if truth:
        expl = f"All {len(non_club)} non‑club members study ≥5.8 hrs/week."
    else:
        viol = non_club[~condition]
        expl = f"{len(viol)} non‑club members study less (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All ninth-grade students study no more than 9.3 hours per week."""
    ninth = df[df["grade_level"] == 9]
    condition = ninth["study_hours_week"] <= 9.3
    truth = condition.all()
    if truth:
        expl = f"All {len(ninth)} ninth‑graders study ≤9.3 hrs/week."
    else:
        viol = ninth[~condition]
        expl = f"{len(viol)} ninth‑graders exceed 9.3 hrs (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All twelfth-grade students have an attendance rate of 96.5% or lower."""
    twelfth = df[df["grade_level"] == 12]
    condition = twelfth["attendance_rate"] <= 96.5
    truth = condition.all()
    if truth:
        expl = f"All {len(twelfth)} twelfth‑graders have attendance ≤96.5%."
    else:
        viol = twelfth[~condition]
        expl = f"{len(viol)} twelfth‑graders exceed 96.5% (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Every student who scored 94 or higher on the test is a club member."""
    high = df[df["test_score"] >= 94]
    condition = high["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} students with score ≥94 are club members."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} high‑scoring students are not club members (ids: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students who study 2.5 hours per week or less achieved a test score of at least 76."""
    low_study = df[df["study_hours_week"] <= 2.5]
    condition = low_study["test_score"] >= 76
    truth = condition.all()
    if truth:
        expl = f"All {len(low_study)} low‑study students scored ≥76."
    else:
        viol = low_study[~condition]
        expl = f"{len(viol)} low‑study students scored below 76 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No student with an attendance rate below 87% scored above 85 on the test."""
    low_att = df[df["attendance_rate"] < 87]
    condition = low_att["test_score"] <= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(low_att)} students with attendance <87% scored ≤85."
    else:
        viol = low_att[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most students (7 out of 15) have an attendance rate above 90%."""
    total = len(df)
    count = (df["attendance_rate"] > 90).sum()
    truth = (total == 15) and (count == 7)
    if truth:
        expl = f"Exactly 7 of the 15 students have attendance >90%."
    else:
        expl = f"Dataset has {total} students; {count} have attendance >90% (expected 7 of 15)."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. More than half of the club members (6 out of 11) earned test scores greater than 80."""
    club = df[df["club_member"]]
    total = len(club)
    count = (club["test_score"] > 80).sum()
    truth = (total == 11) and (count == 6) and (count > total/2)
    if truth:
        expl = f"Exactly 6 of the 11 club members scored >80."
    else:
        expl = f"Club members: {total}; those >80: {count} (expected 6 of 11)."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All eleventh-grade students have an attendance rate above 93%."""
    eleventh = df[df["grade_level"] == 11]
    condition = eleventh["attendance_rate"] > 93
    truth = condition.all()
    if truth:
        expl = f"All {len(eleventh)} eleventh‑graders have attendance >93%."
    else:
        viol = eleventh[~condition]
        expl = f"{len(viol)} eleventh‑graders do not meet the threshold (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Every tenth-grade student earned a test score of at least 79."""
    tenth = df[df["grade_level"] == 10]
    condition = tenth["test_score"] >= 79
    truth = condition.all()
    if truth:
        expl = f"All {len(tenth)} tenth‑graders scored ≥79."
    else:
        viol = tenth[~condition]
        expl = f"{len(viol)} tenth‑graders scored below 79 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All students who study more than 10 hours per week have an attendance rate above 89%."""
    high_study = df[df["study_hours_week"] > 10]
    condition = high_study["attendance_rate"] > 89
    truth = condition.all()
    if truth:
        expl = f"All {len(high_study)} students studying >10 hrs have attendance >89%."
    else:
        viol = high_study[~condition]
        expl = f"{len(viol)} high‑study students have attendance ≤89% (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Club members who study less than 3 hours per week received test scores ranging from 76 to 94."""
    subset = df[(df["club_member"]) & (df["study_hours_week"] < 3)]
    if subset.empty:
        truth = False
        expl = "No club members study <3 hrs, cannot verify range."
    else:
        min_score = subset["test_score"].min()
        max_score = subset["test_score"].max()
        truth = (min_score >= 76) and (max_score <= 94)
        if truth:
            expl = f"{len(subset)} members satisfy the range (min {min_score}, max {max_score})."
        else:
            expl = f"Range violation: min {min_score}, max {max_score} (expected 76‑94)."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There is exactly one student with a test score of 97."""
    count = (df["test_score"] == 97).sum()
    truth = count == 1
    if truth:
        expl = "Exactly one student scored 97."
    else:
        expl = f"{count} students scored 97."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. At least one student studied more than 11 hours in a week."""
    truth = (df["study_hours_week"] > 11).any()
    expl = "Found at least one student with >11 hrs." if truth else "No student exceeds 11 hrs."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. At least one student has an attendance rate below 87%."""
    truth = (df["attendance_rate"] < 87).any()
    expl = "Found at least one student with attendance <87%." if truth else "All attendances are ≥87%."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No non-club member has a test score below 67."""
    non_club = df[~df["club_member"]]
    condition = non_club["test_score"] >= 67
    truth = condition.all()
    if truth:
        expl = f"All {len(non_club)} non‑club members have scores ≥67."
    else:
        viol = non_club[~condition]
        expl = f"{len(viol)} non‑club members scored below 67 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All students with a study‑hour count of 9.3 or higher have attendance rates above 89%."""
    subset = df[df["study_hours_week"] >= 9.3]
    condition = subset["attendance_rate"] > 89
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying ≥9.3 hrs have attendance >89%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The majority of students (10 out of 15) have test scores of 80 or higher."""
    total = len(df)
    count = (df["test_score"] >= 80).sum()
    truth = (total == 15) and (count == 10)
    if truth:
        expl = f"Exactly 10 of the 15 students have scores ≥80."
    else:
        expl = f"Dataset has {total} students; {count} have scores ≥80 (expected 10 of 15)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Club members study on average more than 7 hours per week."""
    club = df[df["club_member"]]
    if club.empty:
        truth = False
        expl = "No club members in data to compute average."
    else:
        avg = club["study_hours_week"].mean()
        truth = avg > 7
        expl = f"Club members average {avg:.2f} hrs/week."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_0.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert club_member to boolean
    df["club_member"] = to_bool(df["club_member"])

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
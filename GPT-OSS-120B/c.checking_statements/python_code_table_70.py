import pandas as pd
import numpy as np

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_bool(series: pd.Series) -> pd.Series:
    """Convert various string/int representations to boolean."""
    mapping = {
        "true": True, "false": False,
        "yes": True, "no": False,
        "1": True, "0": False,
        1: True, 0: False,
        True: True, False: False
    }
    return series.astype(str).str.lower().map(mapping).fillna(False).astype(bool)

def stmt_1(df):
    """1. All students who study fewer than 4 hours per week have test scores of 70 or less."""
    subset = df[df["study_hours_week"] < 4]
    condition = subset["test_score"] <= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying <4h have scores ≤70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. There exists at least one student who studies more than 11 hours per week and has an attendance rate above 95%."""
    condition = (df["study_hours_week"] > 11) & (df["attendance_rate"] > 95)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} student(s) meeting both criteria."
    else:
        expl = "No student studies >11h and has attendance >95%."
    return truth, expl

def stmt_3(df):
    """3. Most students (at least 9 out of 15) have an attendance rate of 90% or higher."""
    count = (df["attendance_rate"] >= 90).sum()
    truth = count >= 9
    expl = f"{count} students have attendance ≥90% (need ≥9)."
    return truth, expl

def stmt_4(df):
    """4. No club member has a test score below 62."""
    club = df[df["club_member"]]
    condition = club["test_score"] >= 62
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have scores ≥62."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members have scores below 62 (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_5(df):
    """5. If a student studies at least 10 hours per week, then their attendance rate is at least 91%."""
    subset = df[df["study_hours_week"] >= 10]
    condition = subset["attendance_rate"] >= 91
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying ≥10h have attendance ≥91%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_6(df):
    """6. All grade 12 students have attendance rates of at least 90%."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["attendance_rate"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade‑12 students meet the attendance threshold."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade‑12 students fall below 90% (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. There exists at least one grade 10 student whose test score exceeds 90."""
    condition = (df["grade_level"] == 10) & (df["test_score"] > 90)
    truth = condition.any()
    expl = f"{condition.sum()} grade‑10 student(s) have scores >90." if truth else "No grade‑10 student exceeds 90."
    return truth, expl

def stmt_8(df):
    """8. Most students (at least 8) study fewer than 8 hours per week."""
    count = (df["study_hours_week"] < 8).sum()
    truth = count >= 8
    expl = f"{count} students study <8h (need ≥8)."
    return truth, expl

def stmt_9(df):
    """9. If a student is a club member, then their attendance rate is at least 90%."""
    club = df[df["club_member"]]
    condition = club["attendance_rate"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have attendance ≥90%."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members below 90% (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_10(df):
    """10. All students with a test score of 90 or above have study hours of at least 4.3 hours per week."""
    subset = df[df["test_score"] >= 90]
    condition = subset["study_hours_week"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑scoring students study ≥4.3h."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (study hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_11(df):
    """11. There exists at least one student with an attendance rate below 88% and who is not a club member."""
    condition = (df["attendance_rate"] < 88) & (~df["club_member"])
    truth = condition.any()
    expl = f"{condition.sum()} student(s) meet both criteria." if truth else "No such student found."
    return truth, expl

def stmt_12(df):
    """12. All grade 9 students have study hours of at least 4.3 hours per week."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["study_hours_week"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade‑9 students study ≥4.3h."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade‑9 students below 4.3h (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_13(df):
    """13. If a student studies more than 11 hours per week, then they are not a club member."""
    subset = df[df["study_hours_week"] > 11]
    condition = ~subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying >11h are non‑members."
    else:
        viol = subset[subset["club_member"]]
        expl = f"{len(viol)} students studying >11h are club members."
    return truth, expl

def stmt_14(df):
    """14. There exists at least one grade 12 student who is a club member and scored above 80 on the test."""
    condition = (df["grade_level"] == 12) & (df["club_member"]) & (df["test_score"] > 80)
    truth = condition.any()
    expl = f"{condition.sum()} grade‑12 club member(s) scored >80." if truth else "No such student found."
    return truth, expl

def stmt_15(df):
    """15. Most students have a study hour count of 9 or less."""
    count = (df["study_hours_week"] <= 9).sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} students study ≤9h (need >50%)."
    return truth, expl

def stmt_16(df):
    """16. All students with attendance rate above 97% have test scores above 70."""
    subset = df[df["attendance_rate"] > 97]
    condition = subset["test_score"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students have scores >70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_17(df):
    """17. There exists at least one student who is both a club member and has a test score below 70."""
    condition = df["club_member"] & (df["test_score"] < 70)
    truth = condition.any()
    expl = f"{condition.sum()} student(s) are club members with score <70." if truth else "No such student found."
    return truth, expl

def stmt_18(df):
    """18. If a student is in grade 11, then their attendance rate is at least 85%."""
    grade11 = df[df["grade_level"] == 11]
    condition = grade11["attendance_rate"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(grade11)} grade‑11 students meet the attendance threshold."
    else:
        viol = grade11[~condition]
        expl = f"{len(viol)} grade‑11 students below 85% (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_19(df):
    """19. All students who have a test score of 93 or higher are not club members."""
    high_scorers = df[df["test_score"] >= 93]
    condition = ~high_scorers["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_scorers)} students scoring ≥93 are non‑members."
    else:
        viol = high_scorers[high_scorers["club_member"]]
        expl = f"{len(viol)} high‑scorers are club members."
    return truth, expl

def stmt_20(df):
    """20. At least two-thirds of the students (10 or more) have attendance rates of 90% or higher."""
    total = len(df)
    required_by_ratio = int(np.ceil(2/3 * total))
    required = max(10, required_by_ratio)
    count = (df["attendance_rate"] >= 90).sum()
    truth = count >= required
    expl = f"{count} students have attendance ≥90% (need ≥{required})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_70.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize club_member to boolean
    if "club_member" in df.columns:
        df["club_member"] = normalize_bool(df["club_member"])
    else:
        df["club_member"] = False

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
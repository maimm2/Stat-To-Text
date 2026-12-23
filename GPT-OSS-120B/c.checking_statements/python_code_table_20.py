import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def to_bool(val):
    if isinstance(val, bool):
        return val
    if pd.isna(val):
        return False
    s = str(val).strip().lower()
    return s in {"true", "1", "yes", "y", "t"}

def stmt_1(df):
    """1. All club members have a test score of at least 69."""
    club = df[df["club_member"]]
    condition = club["test_score"] >= 69
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have test_score ≥ 69."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_2(df):
    """2. All students who study 11.6 hours per week have attendance rates below 92%."""
    subset = df[df["study_hours_week"] == 11.6]
    condition = subset["attendance_rate"] < 92
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying 11.6h have attendance < 92%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_3(df):
    """3. There exists at least one student with a test score of 96."""
    truth = (df["test_score"] == 96).any()
    expl = "Found at least one student with score 96." if truth else "No student has score 96."
    return truth, expl

def stmt_4(df):
    """4. There exists at least one grade‑9 student who is a club member."""
    truth = ((df["grade_level"] == 9) & df["club_member"]).any()
    expl = "At least one grade‑9 club member exists." if truth else "No grade‑9 club members found."
    return truth, expl

def stmt_5(df):
    """5. Most students (9 out of 15) have an attendance rate of at least 93%."""
    total = len(df)
    count = (df["attendance_rate"] >= 93).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} students have attendance ≥ 93%."
    return truth, expl

def stmt_6(df):
    """6. Most students study at least 5 hours per week."""
    total = len(df)
    count = (df["study_hours_week"] >= 5).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} students study ≥ 5h/week."
    return truth, expl

def stmt_7(df):
    """7. No grade‑12 student has a test score below 75."""
    subset = df[df["grade_level"] == 12]
    condition = subset["test_score"] >= 75
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑12 students have test_score ≥ 75."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑12 students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_8(df):
    """8. If a student is in grade 10, then their attendance rate is at least 88%."""
    subset = df[df["grade_level"] == 10]
    condition = subset["attendance_rate"] >= 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑10 students have attendance ≥ 88%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑10 students violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_9(df):
    """9. If a student’s test score is 95 or higher, then they study at least 4.4 hours per week."""
    subset = df[df["test_score"] >= 95]
    condition = subset["study_hours_week"] >= 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑scoring students study ≥ 4.4h/week."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (study_hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_10(df):
    """10. All students with attendance rates above 95% have test scores of at most 95."""
    subset = df[df["attendance_rate"] > 95]
    condition = subset["test_score"] <= 95
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with attendance >95% have test_score ≤ 95."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_11(df):
    """11. There exists at least one grade‑11 student with a test score below 80."""
    truth = ((df["grade_level"] == 11) & (df["test_score"] < 80)).any()
    expl = "Found such a student." if truth else "No grade‑11 student with score < 80."
    return truth, expl

def stmt_12(df):
    """12. Most club members have attendance rates above 90%."""
    club = df[df["club_member"]]
    total = len(club)
    count = (club["attendance_rate"] > 90).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} club members have attendance > 90%."
    return truth, expl

def stmt_13(df):
    """13. No student studies exactly 5.5 hours per week and is a club member."""
    subset = df[(df["study_hours_week"] == 5.5) & df["club_member"]]
    truth = len(subset) == 0
    expl = "No such student found." if truth else f"{len(subset)} student(s) violate the rule."
    return truth, expl

def stmt_14(df):
    """14. If a student’s attendance rate is at least 98%, then their test score is below 80."""
    subset = df[df["attendance_rate"] >= 98]
    condition = subset["test_score"] < 80
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students have score < 80."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_15(df):
    """15. All grade‑9 students have test scores of at least 87."""
    subset = df[df["grade_level"] == 9]
    condition = subset["test_score"] >= 87
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students have score ≥ 87."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑9 students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_16(df):
    """16. All students with a test score of 92 are either in grade 10 or grade 12."""
    subset = df[df["test_score"] == 92]
    condition = subset["grade_level"].isin([10, 12])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with score 92 are in grade 10 or 12."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (grades: {', '.join(map(str, viol['grade_level'].tolist()))})."
    return truth, expl

def stmt_17(df):
    """17. There exists at least one student who studies less than 3 hours per week."""
    truth = (df["study_hours_week"] < 3).any()
    expl = "Found at least one such student." if truth else "No student studies < 3h/week."
    return truth, expl

def stmt_18(df):
    """18. Most students have a test score of 80 or higher."""
    total = len(df)
    count = (df["test_score"] >= 80).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} students have score ≥ 80."
    return truth, expl

def stmt_19(df):
    """19. No grade‑9 student studies more than 8 hours per week."""
    subset = df[df["grade_level"] == 9]
    condition = subset["study_hours_week"] <= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students study ≤ 8h/week."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑9 students violate (study_hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_20(df):
    """20. All students with attendance rates between 94% and 95% inclusive have test scores between 70 and 95 inclusive."""
    subset = df[df["attendance_rate"].between(94, 95, inclusive="both")]
    condition = subset["test_score"].between(70, 95, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students in the attendance range have scores 70‑95."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_20.csv")
    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Convert club_member to boolean
    df["club_member"] = df["club_member"].apply(to_bool)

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
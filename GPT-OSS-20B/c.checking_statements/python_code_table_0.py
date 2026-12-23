import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All club members have attendance rates above 86.0."""
    club = df[df["club_member"]]
    condition = club["attendance_rate"] > 86.0
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have attendance > 86.0."
    else:
        viol = club[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} club members violate the rule (IDs: {ids})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All grade 12 students study less than 8 hours per week."""
    g12 = df[df["grade_level"] == 12]
    condition = g12["study_hours_week"] < 8
    truth = condition.all()
    if truth:
        expl = f"All {len(g12)} grade 12 students study < 8 hours."
    else:
        viol = g12[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} grade 12 students violate the rule (IDs: {ids})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All grade 9 students have attendance rates of at least 87.0."""
    g9 = df[df["grade_level"] == 9]
    condition = g9["attendance_rate"] >= 87.0
    truth = condition.all()
    if truth:
        expl = f"All {len(g9)} grade 9 students have attendance ≥ 87.0."
    else:
        viol = g9[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} grade 9 students violate the rule (IDs: {ids})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All students with study hours less than 3 have attendance rates above 86.0."""
    low_hours = df[df["study_hours_week"] < 3]
    condition = low_hours["attendance_rate"] > 86.0
    truth = condition.all()
    if truth:
        expl = f"All {len(low_hours)} students with <3 study hours have attendance > 86.0."
    else:
        viol = low_hours[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} students violate the rule (IDs: {ids})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most students are club members."""
    total = len(df)
    club_count = df["club_member"].sum()
    proportion = club_count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{club_count}/{total} ({proportion:.2%}) are club members."
    else:
        expl = f"Only {club_count}/{total} ({proportion:.2%}) are club members."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most students have study hours greater than 5."""
    total = len(df)
    count = (df["study_hours_week"] > 5).sum()
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{count}/{total} ({proportion:.2%}) have study hours > 5."
    else:
        expl = f"Only {count}/{total} ({proportion:.2%}) have study hours > 5."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most students have attendance rates above 88.0."""
    total = len(df)
    count = (df["attendance_rate"] > 88.0).sum()
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{count}/{total} ({proportion:.2%}) have attendance > 88.0."
    else:
        expl = f"Only {count}/{total} ({proportion:.2%}) have attendance > 88.0."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No student has a test score below 60."""
    min_score = df["test_score"].min()
    truth = min_score >= 60
    if truth:
        expl = f"Minimum test score is {min_score}."
    else:
        viol = df[df["test_score"] < 60]
        ids = viol["student_id"].tolist()
        expl = f"Students with scores below 60 found (IDs: {ids})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one student with a test score of 97."""
    exists = (df["test_score"] == 97).any()
    if exists:
        ids = df[df["test_score"] == 97]["student_id"].tolist()
        expl = f"Found {len(ids)} student(s) with score 97 (IDs: {ids})."
    else:
        expl = "No student with score 97 found."
    return exists, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one student with study hours greater than 10."""
    exists = (df["study_hours_week"] > 10).any()
    if exists:
        ids = df[df["study_hours_week"] > 10]["student_id"].tolist()
        expl = f"Found {len(ids)} student(s) with >10 study hours (IDs: {ids})."
    else:
        expl = "No student with >10 study hours found."
    return exists, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one student with attendance rate above 95."""
    exists = (df["attendance_rate"] > 95).any()
    if exists:
        ids = df[df["attendance_rate"] > 95]["student_id"].tolist()
        expl = f"Found {len(ids)} student(s) with attendance >95 (IDs: {ids})."
    else:
        expl = "No student with attendance >95 found."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one student with attendance rate below 90."""
    exists = (df["attendance_rate"] < 90).any()
    if exists:
        ids = df[df["attendance_rate"] < 90]["student_id"].tolist()
        expl = f"Found {len(ids)} student(s) with attendance <90 (IDs: {ids})."
    else:
        expl = "No student with attendance <90 found."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one student who is grade 10 and not a club member."""
    exists = ((df["grade_level"] == 10) & (~df["club_member"])).any()
    if exists:
        ids = df[(df["grade_level"] == 10) & (~df["club_member"])]["student_id"].tolist()
        expl = f"Found {len(ids)} grade 10 non‑club members (IDs: {ids})."
    else:
        expl = "No grade 10 non‑club members found."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student who is grade 11 and a club member."""
    exists = ((df["grade_level"] == 11) & (df["club_member"])).any()
    if exists:
        ids = df[(df["grade_level"] == 11) & (df["club_member"])]["student_id"].tolist()
        expl = f"Found {len(ids)} grade 11 club members (IDs: {ids})."
    else:
        expl = "No grade 11 club members found."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one student who is grade 12 and a club member."""
    exists = ((df["grade_level"] == 12) & (df["club_member"])).any()
    if exists:
        ids = df[(df["grade_level"] == 12) & (df["club_member"])]["student_id"].tolist()
        expl = f"Found {len(ids)} grade 12 club members (IDs: {ids})."
    else:
        expl = "No grade 12 club members found."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student with a test score below 70."""
    exists = (df["test_score"] < 70).any()
    if exists:
        ids = df[df["test_score"] < 70]["student_id"].tolist()
        expl = f"Found {len(ids)} student(s) with score <70 (IDs: {ids})."
    else:
        expl = "No student with score <70 found."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. If a student is a club member, then their test score is at least 62."""
    club = df[df["club_member"]]
    condition = club["test_score"] >= 62
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have test score ≥ 62."
    else:
        viol = club[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} club members violate the rule (IDs: {ids})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a student is grade 10, then their attendance rate is at least 87.0."""
    g10 = df[df["grade_level"] == 10]
    condition = g10["attendance_rate"] >= 87.0
    truth = condition.all()
    if truth:
        expl = f"All {len(g10)} grade 10 students have attendance ≥ 87.0."
    else:
        viol = g10[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} grade 10 students violate the rule (IDs: {ids})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a student is grade 10, then their study hours are at most 10.7."""
    g10 = df[df["grade_level"] == 10]
    condition = g10["study_hours_week"] <= 10.7
    truth = condition.all()
    if truth:
        expl = f"All {len(g10)} grade 10 students have study hours ≤ 10.7."
    else:
        viol = g10[~condition]
        ids = viol["student_id"].tolist()
        expl = f"{len(viol)} grade 10 students violate the rule (IDs: {ids})."
    return truth, expl

def main():
    path = "/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_0.csv"
    df = pd.read_csv(path)

    # Convert numeric columns
    for col in ["student_id", "grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert club_member to boolean
    df["club_member"] = df["club_member"].astype(str).str.lower().isin(["true", "1", "yes", "y", "t"])

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()
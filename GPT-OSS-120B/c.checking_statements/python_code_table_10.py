import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students who study 11.1 hours per week have test scores of at least 88."""
    subset = df[df["study_hours_week"] == 11.1]
    condition = subset["test_score"] >= 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying 11.1h have scores ≥88."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All club members have attendance rates of at least 87.6%."""
    members = df[df["club_member"]]
    condition = members["attendance_rate"] >= 87.6
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members meet the attendance threshold."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} member(s) below threshold (rates: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one grade‑12 student with a test score of 91."""
    exists = ((df["grade_level"] == 12) & (df["test_score"] == 91)).any()
    expl = "Found at least one such student." if exists else "No grade‑12 student with score 91."
    return exists, expl

def stmt_4(df: pd.DataFrame):
    """4. No grade‑9 student studies fewer than 2.5 hours per week."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["study_hours_week"] >= 2.5
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade‑9 students study ≥2.5h."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade‑9 student(s) study less (hours: {viol['study_hours_week'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student studies more than 9 hours per week, then their attendance rate is below 95%."""
    cond = df["study_hours_week"] > 9
    subset = df[cond]
    condition = subset["attendance_rate"] < 95
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students >9h have attendance <95%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (attendance: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most club members score at least 85 on the test."""
    members = df[df["club_member"]]
    if len(members) == 0:
        return False, "No club members to evaluate."
    condition = members["test_score"] >= 85
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of {len(members)} members score ≥85."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The only student with an attendance rate above 98% scored below 85 on the test."""
    high_att = df[df["attendance_rate"] > 98]
    count = len(high_att)
    if count != 1:
        expl = f"Expected exactly 1 student >98% attendance, found {count}."
        return False, expl
    truth = high_att.iloc[0]["test_score"] < 85
    expl = f"Student's score is {high_att.iloc[0]['test_score']} (<85)." if truth else "Score is not below 85."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No student with a test score below 70 is a club member."""
    low_score = df[df["test_score"] < 70]
    condition = ~low_score["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(low_score)} low‑scoring students are non‑members."
    else:
        viol = low_score[low_score["club_member"]]
        expl = f"{len(viol)} student(s) with score <70 are members."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a student is in grade 12, then they have a test score of 91."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["test_score"] == 91
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade‑12 students have score 91."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade‑12 student(s) have different scores ({viol['test_score'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The average study hours for grade‑11 students is greater than 6.0 hours per week."""
    grade11 = df[df["grade_level"] == 11]
    if len(grade11) == 0:
        return False, "No grade‑11 students."
    avg = grade11["study_hours_week"].mean()
    truth = avg > 6.0
    expl = f"Average = {avg:.2f} hours."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The student with the highest test score (98) is not a club member."""
    max_score = df["test_score"].max()
    top_students = df[df["test_score"] == max_score]
    if max_score != 98:
        return False, f"Highest score is {max_score}, not 98."
    truth = (~top_students["club_member"]).all()
    if truth:
        expl = f"All {len(top_students)} top scorers are non‑members."
    else:
        viol = top_students[top_students["club_member"]]
        expl = f"{len(viol)} top scorer(s) are members."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All students with attendance rates of at least 95% have test scores of 87 or lower."""
    high_att = df[df["attendance_rate"] >= 95]
    condition = high_att["test_score"] <= 87
    truth = condition.all()
    if truth:
        expl = f"All {len(high_att)} high‑attendance students meet the score limit."
    else:
        viol = high_att[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one student who studies exactly 4.4 hours per week and has an attendance rate above 92%."""
    exists = ((df["study_hours_week"] == 4.4) & (df["attendance_rate"] > 92)).any()
    expl = "Found such a student." if exists else "No matching student."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. Most students study at least 5 hours per week."""
    condition = df["study_hours_week"] >= 5
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of students study ≥5h."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No student who studies more than 10 hours per week has a test score below 88."""
    subset = df[df["study_hours_week"] > 10]
    condition = subset["test_score"] >= 88
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students >10h have scores ≥88."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All grade‑9 students have attendance rates above 89%."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["attendance_rate"] > 89
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade‑9 students have attendance >89%."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade‑9 student(s) below threshold (rates: {viol['attendance_rate'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All club members have test scores of at least 70."""
    members = df[df["club_member"]]
    condition = members["test_score"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} members have scores ≥70."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} member(s) below 70 (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most students have test scores of 85 or higher."""
    condition = df["test_score"] >= 85
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of students have scores ≥85."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No student with attendance below 85% has a test score above 92."""
    low_att = df[df["attendance_rate"] < 85]
    condition = low_att["test_score"] <= 92
    truth = condition.all()
    if truth:
        expl = f"All {len(low_att)} low‑attendance students have scores ≤92."
    else:
        viol = low_att[~condition]
        expl = f"{len(viol)} student(s) violate (scores: {viol['test_score'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The study hour value of 11.1 appears for two students, making it the most frequent study hour amount."""
    counts = df["study_hours_week"].value_counts()
    freq_11_1 = counts.get(11.1, 0)
    max_freq = counts.max() if not counts.empty else 0
    truth = (freq_11_1 == 2) and (freq_11_1 == max_freq)
    if truth:
        expl = "11.1 appears exactly twice and is the mode."
    else:
        expl = f"11.1 count = {freq_11_1}; max frequency = {max_freq}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_10.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize club_member to boolean
    if df["club_member"].dtype != bool:
        df["club_member"] = df["club_member"].astype(str).str.lower().map({
            "true": True, "t": True, "yes": True, "y": True, "1": True,
            "false": False, "f": False, "no": False, "n": False, "0": False
        }).fillna(False)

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
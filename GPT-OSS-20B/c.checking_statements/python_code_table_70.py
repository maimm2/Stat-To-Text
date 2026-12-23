import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All club members have attendance rate above 90%."""
    members = df[df["club_member"]]
    condition = members["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members have attendance > 90%."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} club members violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All grade 12 students have test score at least 68."""
    g12 = df[df["grade_level"] == 12]
    condition = g12["test_score"] >= 68
    truth = condition.all()
    if truth:
        expl = f"All {len(g12)} grade 12 students have test score >= 68."
    else:
        viol = g12[~condition]
        expl = f"{len(viol)} grade 12 students violate the rule (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All grade 9 students have attendance rate above 85%."""
    g9 = df[df["grade_level"] == 9]
    condition = g9["attendance_rate"] > 85
    truth = condition.all()
    if truth:
        expl = f"All {len(g9)} grade 9 students have attendance > 85%."
    else:
        viol = g9[~condition]
        expl = f"{len(viol)} grade 9 students violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All students who study more than 9 hours per week have attendance rate above 90%."""
    study_more9 = df[df["study_hours_week"] > 9]
    condition = study_more9["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(study_more9)} students studying >9h have attendance > 90%."
    else:
        viol = study_more9[~condition]
        expl = f"{len(viol)} students studying >9h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All students with test score above 90 are not club members."""
    high_score = df[df["test_score"] > 90]
    condition = ~high_score["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_score)} students with score >90 are not club members."
    else:
        viol = high_score[~condition]
        expl = f"{len(viol)} students with score >90 are club members (IDs: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students with test score below 70 are club members."""
    low_score = df[df["test_score"] < 70]
    condition = low_score["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(low_score)} students with score <70 are club members."
    else:
        viol = low_score[~condition]
        expl = f"{len(viol)} students with score <70 are not club members (IDs: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students with attendance rate below 90 have test score below 80."""
    low_att = df[df["attendance_rate"] < 90]
    condition = low_att["test_score"] < 80
    truth = condition.all()
    if truth:
        expl = f"All {len(low_att)} students with attendance <90 have score <80."
    else:
        viol = low_att[~condition]
        expl = f"{len(viol)} students with attendance <90 have score >=80 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All students who study between 9 and 12 hours per week have attendance rate above 90%."""
    study_9_12 = df[df["study_hours_week"].between(9, 12, inclusive="both")]
    condition = study_9_12["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(study_9_12)} students studying 9-12h have attendance > 90%."
    else:
        viol = study_9_12[~condition]
        expl = f"{len(viol)} students studying 9-12h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All club members have test score above 60."""
    members = df[df["club_member"]]
    condition = members["test_score"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members have test score > 60."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} club members violate the rule (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All grade 10 students study between 6 and 12 hours per week."""
    g10 = df[df["grade_level"] == 10]
    condition = g10["study_hours_week"].between(6, 12, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(g10)} grade 10 students study 6-12h."
    else:
        viol = g10[~condition]
        expl = f"{len(viol)} grade 10 students violate the rule (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All grade 11 students study less than 10 hours per week."""
    g11 = df[df["grade_level"] == 11]
    condition = g11["study_hours_week"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(g11)} grade 11 students study <10h."
    else:
        viol = g11[~condition]
        expl = f"{len(viol)} grade 11 students violate the rule (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All grade 12 students have attendance rate above 90%."""
    g12 = df[df["grade_level"] == 12]
    condition = g12["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(g12)} grade 12 students have attendance > 90%."
    else:
        viol = g12[~condition]
        expl = f"{len(viol)} grade 12 students violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All students with attendance rate above 90 have test score above 60."""
    high_att = df[df["attendance_rate"] > 90]
    condition = high_att["test_score"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(high_att)} students with attendance >90 have test score >60."
    else:
        viol = high_att[~condition]
        expl = f"{len(viol)} students with attendance >90 have score <=60 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All students who study between 6 and 8 hours per week have attendance rate above 90."""
    study_6_8 = df[df["study_hours_week"].between(6, 8, inclusive="both")]
    condition = study_6_8["attendance_rate"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(study_6_8)} students studying 6-8h have attendance > 90%."
    else:
        viol = study_6_8[~condition]
        expl = f"{len(viol)} students studying 6-8h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All students who study between 6 and 8 hours per week have test score at least 68."""
    study_6_8 = df[df["study_hours_week"].between(6, 8, inclusive="both")]
    condition = study_6_8["test_score"] >= 68
    truth = condition.all()
    if truth:
        expl = f"All {len(study_6_8)} students studying 6-8h have test score >= 68."
    else:
        viol = study_6_8[~condition]
        expl = f"{len(viol)} students studying 6-8h violate the rule (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All students who study between 6 and 8 hours per week have both attendance rate above 90 and test score at least 68."""
    study_6_8 = df[df["study_hours_week"].between(6, 8, inclusive="both")]
    cond_att = study_6_8["attendance_rate"] > 90
    cond_score = study_6_8["test_score"] >= 68
    condition = cond_att & cond_score
    truth = condition.all()
    if truth:
        expl = f"All {len(study_6_8)} students studying 6-8h satisfy both attendance >90 and score >=68."
    else:
        viol = study_6_8[~condition]
        expl = f"{len(viol)} students studying 6-8h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))}, score: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students who study between 4 and 6 hours per week are in grade 9 or grade 12."""
    study_4_6 = df[df["study_hours_week"].between(4, 6, inclusive="both")]
    condition = study_4_6["grade_level"].isin([9, 12])
    truth = condition.all()
    if truth:
        expl = f"All {len(study_4_6)} students studying 4-6h are in grade 9 or 12."
    else:
        viol = study_4_6[~condition]
        expl = f"{len(viol)} students studying 4-6h are not in grade 9 or 12 (grades: {', '.join(map(str, viol['grade_level'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All students who study between 4 and 6 hours per week have attendance rate above 85."""
    study_4_6 = df[df["study_hours_week"].between(4, 6, inclusive="both")]
    condition = study_4_6["attendance_rate"] > 85
    truth = condition.all()
    if truth:
        expl = f"All {len(study_4_6)} students studying 4-6h have attendance > 85%."
    else:
        viol = study_4_6[~condition]
        expl = f"{len(viol)} students studying 4-6h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students who study between 4 and 6 hours per week have test score at least 68."""
    study_4_6 = df[df["study_hours_week"].between(4, 6, inclusive="both")]
    condition = study_4_6["test_score"] >= 68
    truth = condition.all()
    if truth:
        expl = f"All {len(study_4_6)} students studying 4-6h have test score >= 68."
    else:
        viol = study_4_6[~condition]
        expl = f"{len(viol)} students studying 4-6h violate the rule (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All students who study between 4 and 6 hours per week have both attendance rate above 85 and test score at least 68."""
    study_4_6 = df[df["study_hours_week"].between(4, 6, inclusive="both")]
    cond_att = study_4_6["attendance_rate"] > 85
    cond_score = study_4_6["test_score"] >= 68
    condition = cond_att & cond_score
    truth = condition.all()
    if truth:
        expl = f"All {len(study_4_6)} students studying 4-6h satisfy both attendance >85 and score >=68."
    else:
        viol = study_4_6[~condition]
        expl = f"{len(viol)} students studying 4-6h violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))}, score: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_70.csv")

    # Convert numeric columns safely
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        except Exception:
            pass

    # Convert club_member to boolean if not already
    if df["club_member"].dtype == "bool":
        pass
    elif pd.api.types.is_numeric_dtype(df["club_member"]):
        df["club_member"] = df["club_member"].astype(bool)
    else:
        df["club_member"] = df["club_member"].astype(str).str.lower().isin(["true", "1", "yes", "t", "y"])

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
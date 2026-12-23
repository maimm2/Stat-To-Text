import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a grade level between 9 and 12."""
    needed = ["grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    truth = bool(local["grade_level"].between(9, 12, inclusive="both").all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["grade_level"]].to_dict(orient="records")
        expl = f"Found {len(local[local['grade_level'] < 9 | local['grade_level'] > 12])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table who is a club member."""
    needed = ["club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    truth = bool(club_member_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["club_member"]].to_dict(orient="records")
        expl = f"Found {len(local[~club_member_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students with a test score above 70, their attendance rate is above 90."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 70
    consequent = local["attendance_rate"] > 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most students in the table have a study hours per week between 3.2 and 12."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"].between(3.2, 12, inclusive="both").mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[local['study_hours_week'] < 3.2 | local['study_hours_week'] > 12])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No students in the table have a test score below 62 and are not club members."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    antecedent = (local["test_score"] < 62) & (~club_member_yes)

    truth = bool(antecedent.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score", "club_member"]].to_dict(orient="records")
        expl = f"Found {len(local[antecedent])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student has a test score above 90, then their study hours per week are above 6.4."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 90
    consequent = local["study_hours_week"] > 6.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students with a grade level of 9 have a study hours per week above 4.3."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 9
    consequent = local["study_hours_week"] > 4.3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one student in the table who is not a club member and has a test score above 70."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")

    antecedent = (~club_member_yes) & (local["test_score"] > 70)

    truth = bool(antecedent.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["club_member", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[~antecedent])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all students with a study hours per week above 9, their test score is above 64."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 9
    consequent = local["test_score"] > 64

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students in the table have an attendance rate above 90."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    truth = bool(local["attendance_rate"].gt(90).mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(local[local['attendance_rate'] <= 90])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a student is a club member, then their test score is above 70."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")

    antecedent = club_member_yes
    consequent = local["test_score"] > 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All students with a test score above 70 have a study hours per week above 3.2."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 70
    consequent = local["study_hours_week"] > 3.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one student in the table who has a study hours per week above 6.4 and is not a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    antecedent = (local["study_hours_week"] > 6.4) & (~club_member_yes)

    truth = bool(antecedent.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["study_hours_week", "club_member"]].to_dict(orient="records")
        expl = f"Found {len(local[~antecedent])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All students with a grade level of 12 have a study hours per week above 4.3."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 12
    consequent = local["study_hours_week"] > 4.3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No students in the table have a test score above 92 and a study hours per week below 6.4."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["test_score"] > 92) & (local["study_hours_week"] < 6.4)

    truth = bool(antecedent.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[antecedent])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student has a study hours per week above 9, then their attendance rate is above 90."""
    needed = ["study_hours_week", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 9
    consequent = local["attendance_rate"] > 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students with a test score above 70 have an attendance rate above 85.7."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 70
    consequent = local["attendance_rate"] > 85.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in the table who has a test score above 70 and a study hours per week above 6.4."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["test_score"] > 70) & (local["study_hours_week"] > 6.4)

    truth = bool(antecedent.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[~antecedent])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all students with a study hours per week above 6.4, their test score is above 64."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 6.4
    consequent = local["test_score"] > 64

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most students in the table have a test score above 70."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].gt(70).mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[local['test_score'] <= 70])} violating rows. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_70.csv")
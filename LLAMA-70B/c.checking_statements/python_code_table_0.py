import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a study hours per week value between 2.3 and 11.9 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = (local["study_hours_week"] >= 2.3) & (local["study_hours_week"] <= 11.9)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table whose attendance rate is greater than 96%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 96
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate greater than 96%. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate greater than 96%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students in grade level 9, their test score is less than 95."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 9
    consequent = local["test_score"] < 95

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a student is in grade level 12, then their attendance rate is greater than 86%."""
    needed = ["grade_level", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["grade_level", "attendance_rate"])

    antecedent = local["grade_level"] == 12
    consequent = local["attendance_rate"] > 86

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most students in the table have a test score less than 90."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = local["test_score"] < 90
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have a test score less than 90."
    else:
        expl = f"Most students do not have a test score less than 90."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No student in the table has a study hours per week value greater than 12 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] > 12
    truth = bool(~mask.any())

    if truth:
        expl = f"No students have a study hours per week value greater than 12 hours."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with study hours per week value greater than 12 hours. Example rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students who are club members have an attendance rate greater than 86%."""
    needed = ["club_member", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    consequent = local["attendance_rate"] > 86

    applicable = local[club_member]
    viol = local[club_member & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one student in the table whose test score is greater than 90 and is not a club member."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (local["test_score"] > 90) & (~club_member)

    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with test score greater than 90 and not a club member. Example rows: {preview}."
    else:
        expl = f"No students found with test score greater than 90 and not a club member."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all students in grade level 10, their study hours per week value is greater than 5 hours."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["grade_level", "study_hours_week"])

    antecedent = local["grade_level"] == 10
    consequent = local["study_hours_week"] > 5

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student has a study hours per week value greater than 9 hours, then their attendance rate is greater than 89%."""
    needed = ["study_hours_week", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "attendance_rate"])

    antecedent = local["study_hours_week"] > 9
    consequent = local["attendance_rate"] > 89

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most students in the table have an attendance rate greater than 87%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 87
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have an attendance rate greater than 87%."
    else:
        expl = f"Most students do not have an attendance rate greater than 87%."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No student in the table has a test score greater than 97 and is in grade level 9."""
    needed = ["test_score", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["test_score", "grade_level"])

    mask = (local["test_score"] > 97) & (local["grade_level"] == 9)
    truth = bool(~mask.any())

    if truth:
        expl = f"No students have a test score greater than 97 and are in grade level 9."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with test score greater than 97 and in grade level 9. Example rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All students who are not club members have a test score less than 92."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    consequent = local["test_score"] < 92

    applicable = local[~club_member]
    viol = local[~club_member & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student in the table whose attendance rate is greater than 94% and is in grade level 10."""
    needed = ["attendance_rate", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["attendance_rate", "grade_level"])

    mask = (local["attendance_rate"] > 94) & (local["grade_level"] == 10)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate greater than 94% and in grade level 10. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate greater than 94% and in grade level 10."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all students in grade level 11, their study hours per week value is greater than 10 hours."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["grade_level", "study_hours_week"])

    antecedent = local["grade_level"] == 11
    consequent = local["study_hours_week"] > 10

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student is in grade level 12, then their study hours per week value is less than 8 hours."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["grade_level", "study_hours_week"])

    antecedent = local["grade_level"] == 12
    consequent = local["study_hours_week"] < 8

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most students in the table have a study hours per week value less than 10 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 10
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have a study hours per week value less than 10 hours."
    else:
        expl = f"Most students do not have a study hours per week value less than 10 hours."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No student in the table has a test score less than 62 and is a club member."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (local["test_score"] < 62) & club_member
    truth = bool(~mask.any())

    if truth:
        expl = f"No students have a test score less than 62 and are a club member."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with test score less than 62 and a club member. Example rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students who have a study hours per week value less than 3 hours are in grade level 9."""
    needed = ["study_hours_week", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "grade_level"])

    antecedent = local["study_hours_week"] < 3
    consequent = local["grade_level"] == 9

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one student in the table whose attendance rate is greater than 96% and has a test score greater than 90."""
    needed = ["attendance_rate", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["attendance_rate", "test_score"])

    mask = (local["attendance_rate"] > 96) & (local["test_score"] > 90)
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate greater than 96% and test score greater than 90. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate greater than 96% and test score greater than 90."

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
    main("./GPT-3-Tables/table_0.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a test score between 65 and 98."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = (local["test_score"] >= 65) & (local["test_score"] <= 98)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table who studies more than 10 hours per week."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] > 10
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student who studies more than 10 hours per week."
    else:
        expl = f"No students study more than 10 hours per week."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students in the table have an attendance rate greater than 85%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 85
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have an attendance rate greater than 85%."
    else:
        expl = f"Most students do not have an attendance rate greater than 85%."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a student is in grade level 12, then their test score is greater than or equal to 91."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 12
    consequent = local["test_score"] >= 91

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No student in the table has a study hour per week greater than 11 and is a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (local["study_hours_week"] > 11) & club_member

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No students have a study hour per week greater than 11 and are a club member."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students who are club members have a test score less than or equal to 91."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = club_member & (local["test_score"] > 91)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All club members have a test score less than or equal to 91."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one student in the table who has an attendance rate greater than 96%."""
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
        expl = f"Found at least one student who has an attendance rate greater than 96%."
    else:
        expl = f"No students have an attendance rate greater than 96%."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most students in the table have a study hour per week less than 6."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 6
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have a study hour per week less than 6."
    else:
        expl = f"Most students do not have a study hour per week less than 6."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a student has a study hour per week greater than 6, then their test score is greater than or equal to 84."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "test_score"])

    antecedent = local["study_hours_week"] > 6
    consequent = local["test_score"] >= 84

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All students in grade level 9 have a test score less than or equal to 98."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    mask = (local["grade_level"] == 9) & (local["test_score"] > 98)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All students in grade level 9 have a test score less than or equal to 98."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one student in the table who has a test score less than 70."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = local["test_score"] < 70
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student who has a test score less than 70."
    else:
        expl = f"No students have a test score less than 70."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No student in the table has a study hour per week greater than 11 and is in grade level 9."""
    needed = ["study_hours_week", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "grade_level"])

    mask = (local["study_hours_week"] > 11) & (local["grade_level"] == 9)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No students have a study hour per week greater than 11 and are in grade level 9."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most students in the table have an attendance rate greater than 90%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 90
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have an attendance rate greater than 90%."
    else:
        expl = f"Most students do not have an attendance rate greater than 90%."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a student is a club member, then their study hour per week is greater than or equal to 2.7."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    antecedent = club_member
    consequent = local["study_hours_week"] >= 2.7

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All students who are not club members have a test score greater than or equal to 80."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (~club_member) & (local["test_score"] < 80)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All non-club members have a test score greater than or equal to 80."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student in the table who has an attendance rate less than 85%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] < 85
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student who has an attendance rate less than 85%."
    else:
        expl = f"No students have an attendance rate less than 85%."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most students in the table have a study hour per week less than 8."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 8
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have a study hour per week less than 8."
    else:
        expl = f"Most students do not have a study hour per week less than 8."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a student has a study hour per week greater than 8, then their test score is less than or equal to 91."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "test_score"])

    antecedent = local["study_hours_week"] > 8
    consequent = local["test_score"] <= 91

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students in grade level 11 have a test score greater than or equal to 84."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    mask = (local["grade_level"] == 11) & (local["test_score"] < 84)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"All students in grade level 11 have a test score greater than or equal to 84."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No student in the table has a study hour per week less than 2.5 and is a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (local["study_hours_week"] < 2.5) & club_member

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No students have a study hour per week less than 2.5 and are a club member."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_10.csv")
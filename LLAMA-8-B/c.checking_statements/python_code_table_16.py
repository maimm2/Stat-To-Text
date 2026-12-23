import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table are either guards, forwards, or centers."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = local["position"].isin(["guard", "forward", "center"]).all()

    if truth:
        expl = f"All players are either guards, forwards, or centers."
    else:
        preview = local[~local["position"].isin(["guard", "forward", "center"])].to_dict(orient="records")
        expl = f"Found {len(local[~local['position'].isin(['guard', 'forward', 'center'])])} players who are not guards, forwards, or centers. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one player in the table who is a guard."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = local["position"].isin(["guard"]).any()

    if truth:
        expl = f"There exists at least one player who is a guard."
    else:
        expl = f"No players are guards."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players in the table have played more than 60 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] > 60.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"Most players have played more than 60 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played 60 games or less. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No player in the table has played fewer than 59 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 59.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played fewer than 59 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played fewer than 59 games. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a forward, then their age is either 20, 22, 23, 25, 26, 27, 28, 30, 34, or 35."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["age"].isin([20, 22, 23, 25, 26, 27, 28, 30, 34, 35])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players in the table have played at least 59 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 59.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"All players have played at least 59 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played fewer than 59 games. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one player in the table who is a center."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    truth = local["position"].isin(["center"]).any()

    if truth:
        expl = f"There exists at least one player who is a center."
    else:
        expl = f"No players are centers."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a guard, then their age is either 20, 21, 23, 25, 26, 28, or 30."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().eq("guard")
    consequent = local["age"].isin([20, 21, 23, 25, 26, 28, 30])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most players in the table have played more than 70 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] > 70.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"Most players have played more than 70 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played 70 games or less. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No player in the table has played more than 78 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] <= 78.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played more than 78 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played more than 78 games. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a forward, then their minutes per game are greater than 24.2."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["minutes_per_game"] > 24.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players in the table have played at least 59 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 59.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"All players have played at least 59 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played fewer than 59 games. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player in the table who has played exactly 61 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] == 61.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"There exists at least one player who has played exactly 61 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"No players have played exactly 61 games. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their points per game are greater than 13.7."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("guard")
    consequent = local["points_per_game"] > 13.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most players in the table have rebounds per game greater than 3.0."""

    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = local["rebounds_per_game"] > 3.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"Most players have rebounds per game greater than 3.0."
    else:
        preview = viol[["rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have rebounds per game 3.0 or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No player in the table has rebounds per game less than 3.0."""

    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = local["rebounds_per_game"] >= 3.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"No players have rebounds per game less than 3.0."
    else:
        preview = viol[["rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have rebounds per game less than 3.0. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player is a center, then their age is either 27 or 28."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["age"].isin([27, 28])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players in the table have played at least 59 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 59.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"All players have played at least 59 games."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played fewer than 59 games. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player in the table who has assists per game greater than 2.2."""

    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    truth = local["assists_per_game"] > 2.2

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"There exists at least one player who has assists per game greater than 2.2."
    else:
        expl = f"No players have assists per game greater than 2.2."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a forward, then their minutes per game are greater than 24.2."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["minutes_per_game"] > 24.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["position", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_16.csv")
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table are either guards, centers, or forwards."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    viol = local[~local["position"].isin(["G", "C", "F"])]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one guard in the table who plays more than 60 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    viol = local[(local["position"] == "G") & (local["games_played"] <= 60)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all guards in the table, their points per game are less than 25."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].eq("G")
    consequent = local["points_per_game"] < 25

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players in the table have played more than 60 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    viol = local[local["games_played"] <= 60]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player in the table has played less than 60 games and has more than 5 rebounds per game."""

    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    viol = local[(local["games_played"] < 60) & (local["rebounds_per_game"] > 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["games_played", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a player is a center, then their age is greater than 32."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].eq("C")
    consequent = local["age"] > 32

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. For all players with more than 5 rebounds per game, their minutes per game are greater than 30."""

    needed = ["rebounds_per_game", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game", "minutes_per_game"])

    antecedent = local["rebounds_per_game"] > 5
    consequent = local["minutes_per_game"] > 30

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["rebounds_per_game", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one player in the table who is a forward and has more than 8 rebounds per game."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    viol = local[(local["position"] == "F") & (local["rebounds_per_game"] <= 8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All players in the table have an age between 22 and 34."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    viol = local[~local["age"].between(22, 34, inclusive="both")]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most players in the table have an age between 24 and 32."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    viol = local[~local["age"].between(24, 32, inclusive="both")]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a guard, then their assists per game are greater than 3.5."""

    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    antecedent = local["position"].eq("G")
    consequent = local["assists_per_game"] > 3.5

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "assists_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all players with more than 7 assists per game, their points per game are greater than 15."""

    needed = ["assists_per_game", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game", "points_per_game"])

    antecedent = local["assists_per_game"] > 7
    consequent = local["points_per_game"] > 15

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["assists_per_game", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player in the table who is a center and has more than 5 assists per game."""

    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    viol = local[(local["position"] == "C") & (local["assists_per_game"] <= 5)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "assists_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No player in the table has more than 7 assists per game and plays less than 65 games."""

    needed = ["assists_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["assists_per_game", "games_played"])

    viol = local[(local["assists_per_game"] > 7) & (local["games_played"] < 65)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["assists_per_game", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a forward, then their points per game are greater than 12."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].eq("F")
    consequent = local["points_per_game"] > 12

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. For all players with more than 12 points per game, their minutes per game are greater than 30."""

    needed = ["points_per_game", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "minutes_per_game"])

    antecedent = local["points_per_game"] > 12
    consequent = local["minutes_per_game"] > 30

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["points_per_game", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one player in the table who is a guard and has more than 20 points per game."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    viol = local[(local["position"] == "G") & (local["points_per_game"] <= 20)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players in the table have played more than 65 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    viol = local[local["games_played"] <= 65]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a player is a center, then their rebounds per game are greater than 4.5."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].eq("C")
    consequent = local["rebounds_per_game"] > 4.5

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all players with more than 4.5 rebounds per game, their age is greater than 32."""

    needed = ["rebounds_per_game", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game", "age"])

    antecedent = local["rebounds_per_game"] > 4.5
    consequent = local["age"] > 32

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = viol[["rebounds_per_game", "age"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_96.csv")
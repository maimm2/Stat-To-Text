import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players are either forwards, guards, or centers."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()

    truth = local["position"].isin(["Forwards", "Guards", "Centers"]).all()

    if truth:
        expl = f"All players are either forwards, guards, or centers."
    else:
        preview = local[~local["position"].isin(["Forwards", "Guards", "Centers"])].to_dict(orient="records")
        expl = f"Found {len(local[~local['position'].isin(['Forwards', 'Guards', 'Centers'])])} players who are not forwards, guards, or centers. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one player who is a forward."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()

    truth = local["position"].isin(["Forwards"]).any()

    if truth:
        expl = f"There exists at least one player who is a forward."
    else:
        preview = local[~local["position"].isin(["Forwards"])].to_dict(orient="records")
        expl = f"No player is a forward. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players have played more than 60 games."""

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
        expl = f"No players have played 60 or fewer games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played 60 or fewer games. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No player has played less than 58 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 58.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played less than 58 games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played less than 58 games. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a center, then their age is 22, 27, 29, 33, or 34."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Centers")
    consequent = local["age"].isin([22, 27, 29, 33, 34])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players who are guards have played more than 60 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["games_played"] > 60.0

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one player who is a guard and has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["games_played"] > 70.0

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player is a guard and has played more than 70 games."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are guards and have played more than 70 games. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a forward, then their age is 21, 21, 29, or 34."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Forwards")
    consequent = local["age"].isin([21, 21, 29, 34])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most players have played more than 70 games."""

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
        expl = f"No players have played 70 or fewer games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played 70 or fewer games. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No player has played less than 62 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 62.0

    viol = local[~truth]

    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played less than 62 games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played less than 62 games. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a center, then their minutes per game are 25.5, 27.6, 28.3, 31.5, 34.0, or 34.4."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Centers")
    consequent = local["minutes_per_game"].isin([25.5, 27.6, 28.3, 31.5, 34.0, 34.4])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players who are guards have an age of 28, 30, 31, or 34."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["age"].isin([28, 30, 31, 34])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player who is a center and has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Centers")
    consequent = local["games_played"] > 70.0

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player is a center and has played more than 70 games."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are centers and have played more than 70 games. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their points per game are 15.4, 18.9, 20.7, or 24.3."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["points_per_game"].isin([15.4, 18.9, 20.7, 24.3])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most players have an age of 20, 21, 22, 27, 28, 29, 30, 31, 33, or 34."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    truth = local["age"].isin([20, 21, 22, 27, 28, 29, 30, 31, 33, 34]).all()

    if truth:
        expl = f"Most players have an age of 20, 21, 22, 27, 28, 29, 30, 31, 33, or 34."
    else:
        preview = local[~local["age"].isin([20, 21, 22, 27, 28, 29, 30, 31, 33, 34])].to_dict(orient="records")
        expl = f"Found {len(local[~local['age'].isin([20, 21, 22, 27, 28, 29, 30, 31, 33, 34])])} players who do not have an age of 20, 21, 22, 27, 28, 29, 30, 31, 33, or 34. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No player has an age of 23, 24, 25, 26, 32, or 35."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    truth = local["age"].isin([23, 24, 25, 26, 32, 35]).all()

    if truth:
        expl = f"No player has an age of 23, 24, 25, 26, 32, or 35."
    else:
        preview = local[~local["age"].isin([23, 24, 25, 26, 32, 35])].to_dict(orient="records")
        expl = f"Found {len(local[~local['age'].isin([23, 24, 25, 26, 32, 35])])} players who have an age of 23, 24, 25, 26, 32, or 35. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player is a center, then their rebounds per game are 4.6, 4.8, 6.0, 9.6, 10.2, or 10.5."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Centers")
    consequent = local["rebounds_per_game"].isin([4.6, 4.8, 6.0, 9.6, 10.2, 10.5])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players who are guards have played more than 60 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["games_played"] > 60.0

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player who is a forward and has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Forwards")
    consequent = local["games_played"] > 70.0

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player is a forward and has played more than 70 games."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are forwards and have played more than 70 games. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a guard, then their assists per game are 2.8, 5.6, 5.7, or 6.0."""

    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.title()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    antecedent = local["position"].astype(str).str.strip().str.title().eq("Guards")
    consequent = local["assists_per_game"].isin([2.8, 5.6, 5.7, 6.0])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "assists_per_game"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_76.csv")
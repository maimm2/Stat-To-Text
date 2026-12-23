import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players are either a center, forward, or guard."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["position"])

    truth = local["position"].isin(["center", "forward", "guard"]).all()

    if truth:
        expl = f"All players are either a center, forward, or guard."
    else:
        preview = local[~local["position"].isin(["center", "forward", "guard"])].to_dict(orient="records")
        expl = f"Found {len(local[~local['position'].isin(['center', 'forward', 'guard'])])} players who are not a center, forward, or guard. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one player who is a center."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["position"])

    truth = local["position"].isin(["center"]).any()

    if truth:
        expl = f"There exists at least one player who is a center."
    else:
        preview = local[~local["position"].isin(["center"])].to_dict(orient="records")
        expl = f"No players are a center. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players have played more than 58 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] > 58.0

    viol = local[~truth]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played 58 or fewer games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played 58 or fewer games. Violating rows: {preview}."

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
        expl = f"All players have played 58 or more games."
    else:
        preview = viol[["player_id", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played less than 58 games. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a forward, then their age is either 20, 21, 22, 27, 31, or 33."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].eq("forward")
    consequent = local["age"].isin([20, 21, 22, 27, 31, 33])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players who are guards have played more than 61 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].eq("guard")
    consequent = local["games_played"] > 61.0

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one player who is a guard and has played more than 61 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].eq("guard")
    consequent = local["games_played"] > 61.0

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players are a guard and have played 61 or fewer games."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are a guard and have played 61 or fewer games. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a center, then their age is either 20, 26, or 28."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].eq("center")
    consequent = local["age"].isin([20, 26, 28])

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
    """10. No player has played less than 58 games and is a guard."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = (local["position"].eq("guard")) & (local["games_played"] < 58.0)

    viol = local[antecedent]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players have played less than 58 games and are a guard."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played less than 58 games and are a guard. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a forward and has played more than 70 games, then their age is either 21, 22, 27, or 31."""

    needed = ["position", "games_played", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["games_played", "age"])

    antecedent = (local["position"].eq("forward")) & (local["games_played"] > 70.0)
    consequent = local["age"].isin([21, 22, 27, 31])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players who are centers have played more than 58 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = local["position"].eq("center")
    consequent = local["games_played"] > 58.0

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player who is a forward and has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    antecedent = (local["position"].eq("forward")) & (local["games_played"] > 70.0)

    viol = local[antecedent]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players are a forward and have played 70 or fewer games."
    else:
        preview = viol[["player_id", "position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are a forward and have played 70 or fewer games. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their minutes per game is greater than 26.2."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].eq("guard")
    consequent = local["minutes_per_game"] > 26.2

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most players have a points per game of more than 14.4."""

    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = local["points_per_game"] > 14.4

    viol = local[~truth]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players have a points per game of 14.4 or fewer."
    else:
        preview = viol[["player_id", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have a points per game of 14.4 or fewer. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No player has a points per game of less than 13.5."""

    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = local["points_per_game"] >= 13.5

    viol = local[~truth]
    truth = bool(viol.empty)

    if truth:
        expl = f"All players have a points per game of 13.5 or more."
    else:
        preview = viol[["player_id", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have a points per game of less than 13.5. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player is a forward and has played more than 70 games, then their rebounds per game is greater than 3.6."""

    needed = ["position", "games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    antecedent = (local["position"].eq("forward")) & (local["games_played"] > 70.0)
    consequent = local["rebounds_per_game"] > 3.6

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "games_played", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players who are guards have a points per game of more than 13.8."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].eq("guard")
    consequent = local["points_per_game"] > 13.8

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player who is a forward and has a rebounds per game of more than 10.5."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].eq("forward")
    consequent = local["rebounds_per_game"] > 10.5

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No players are a forward and have a rebounds per game of 10.5 or fewer."
    else:
        preview = viol[["player_id", "position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are a forward and have a rebounds per game of 10.5 or fewer. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a center, then their minutes per game is greater than 24.8."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].eq("center")
    consequent = local["minutes_per_game"] > 24.8

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["player_id", "position", "minutes_per_game"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_6.csv")
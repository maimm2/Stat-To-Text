import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table have played at least 59 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = bool((local["games_played"] >= 59).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['games_played'] < 59])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one guard in the table whose points per game is greater than 23."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    guard = local["position"].astype(str).str.strip().eq("guard")
    truth = bool(((local["points_per_game"] > 23) & guard).any())

    if truth:
        expl = f"Found at least one guard with points per game greater than 23."
    else:
        expl = f"No guard found with points per game greater than 23."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players in the table have a minutes per game average between 25 and 35 minutes."""
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    mask = (local["minutes_per_game"] >= 25) & (local["minutes_per_game"] <= 35)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have minutes per game average between 25 and 35 minutes."
    else:
        expl = f"Not most players have minutes per game average between 25 and 35 minutes."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a player is a center, then their rebounds per game is greater than 5."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["rebounds_per_game"] > 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player in the table has played more than 78 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = bool((local["games_played"] <= 78).all())

    if truth:
        expl = f"No player has played more than 78 games."
    else:
        preview = local[local["games_played"] > 78][needed].to_dict(orient="records")
        expl = f"Found {len(local[local['games_played'] > 78])} players who played more than 78 games. Players: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players with an age greater than 30 have a points per game average less than 25."""
    needed = ["age", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["age", "points_per_game"])

    antecedent = local["age"] > 30
    consequent = local["points_per_game"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one forward in the table whose assists per game is greater than 6."""
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    forward = local["position"].astype(str).str.strip().eq("forward")
    truth = bool(((local["assists_per_game"] > 6) & forward).any())

    if truth:
        expl = f"Found at least one forward with assists per game greater than 6."
    else:
        expl = f"No forward found with assists per game greater than 6."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most guards in the table have a points per game average greater than 15."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    guard = local["position"].astype(str).str.strip().eq("guard")
    mask = (local["points_per_game"] > 15) & guard
    truth = bool(mask.sum() > len(local[guard]) / 2)

    if truth:
        expl = f"Most guards have points per game average greater than 15."
    else:
        expl = f"Not most guards have points per game average greater than 15."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a player has a rebounds per game average greater than 10, then they are a guard."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["rebounds_per_game"] > 10
    consequent = local["position"].astype(str).str.strip().eq("guard")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players with a minutes per game average greater than 35 have an age less than 25."""
    needed = ["age", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["age", "minutes_per_game"])

    antecedent = local["minutes_per_game"] > 35
    consequent = local["age"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player in the table whose points per game is greater than 25."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = bool((local["points_per_game"] > 25).any())

    if truth:
        expl = f"Found at least one player with points per game greater than 25."
    else:
        expl = f"No player found with points per game greater than 25."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player in the table has an assists per game average greater than 8."""
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    truth = bool((local["assists_per_game"] <= 8).all())

    if truth:
        expl = f"No player has assists per game average greater than 8."
    else:
        preview = local[local["assists_per_game"] > 8][needed].to_dict(orient="records")
        expl = f"Found {len(local[local['assists_per_game'] > 8])} players who have assists per game average greater than 8. Players: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All centers in the table have a rebounds per game average greater than 5."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    center = local["position"].astype(str).str.strip().eq("center")
    truth = bool(((local["rebounds_per_game"] > 5) & center).all())

    if truth:
        expl = f"All centers have rebounds per game average greater than 5."
    else:
        preview = local[center & (local["rebounds_per_game"] <= 5)][needed].to_dict(orient="records")
        expl = f"Found {len(local[center & (local['rebounds_per_game'] <= 5)])} centers who have rebounds per game average less than or equal to 5. Centers: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players in the table have a points per game average between 10 and 25."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    mask = (local["points_per_game"] >= 10) & (local["points_per_game"] <= 25)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have points per game average between 10 and 25."
    else:
        expl = f"Not most players have points per game average between 10 and 25."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a forward, then their rebounds per game is less than 10."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["rebounds_per_game"] < 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player in the table whose minutes per game average is greater than 35."""
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    truth = bool((local["minutes_per_game"] > 35).any())

    if truth:
        expl = f"Found at least one player with minutes per game average greater than 35."
    else:
        expl = f"No player found with minutes per game average greater than 35."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players with an age less than 25 have a points per game average greater than 20."""
    needed = ["age", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["age", "points_per_game"])

    antecedent = local["age"] < 25
    consequent = local["points_per_game"] > 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No player in the table has a rebounds per game average less than 3."""
    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = bool((local["rebounds_per_game"] >= 3).all())

    if truth:
        expl = f"No player has rebounds per game average less than 3."
    else:
        preview = local[local["rebounds_per_game"] < 3][needed].to_dict(orient="records")
        expl = f"Found {len(local[local['rebounds_per_game'] < 3])} players who have rebounds per game average less than 3. Players: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most players in the table have an assists per game average between 2 and 6."""
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    mask = (local["assists_per_game"] >= 2) & (local["assists_per_game"] <= 6)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have assists per game average between 2 and 6."
    else:
        expl = f"Not most players have assists per game average between 2 and 6."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player has a points per game average greater than 20, then they are not a center."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["points_per_game"] > 20
    consequent = ~(local["position"].astype(str).str.strip().eq("center"))

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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
    main("./GPT-3-Tables/table_86.csv")
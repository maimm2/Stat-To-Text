import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards average between 24.2 and 32.8 minutes per game."""
    guards = df[df["position"].str.lower() == "guard"]
    if guards.empty:
        return True, "No guards in dataset, condition vacuously true."
    condition = guards["minutes_per_game"].between(24.2, 32.8, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have minutes_per_game within 24.2‑32.8."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the range (minutes: {viol['minutes_per_game'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one forward who recorded more than 7 assists per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    truth = (forwards["assists_per_game"] > 7).any()
    if truth:
        player = forwards[forwards["assists_per_game"] > 7].iloc[0]
        expl = f"Forward {player['player_id']} has {player['assists_per_game']} assists."
    else:
        expl = "No forward exceeds 7 assists per game."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All players have points per game above 12."""
    condition = df["points_per_game"] > 12
    truth = condition.all()
    if truth:
        expl = "Every player scores >12 points per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) have ≤12 points (values: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No center averages fewer than 3 rebounds per game."""
    centers = df[df["position"].str.lower() == "center"]
    if centers.empty:
        return True, "No centers in dataset, condition vacuously true."
    condition = centers["rebounds_per_game"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have rebounds_per_game ≥3."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) have <3 rebounds (values: {viol['rebounds_per_game'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is 20 years old, then they have at least 6.1 assists per game."""
    age20 = df[df["age"] == 20]
    if age20.empty:
        return True, "No 20‑year‑old players, condition vacuously true."
    condition = age20["assists_per_game"] >= 6.1
    truth = condition.all()
    if truth:
        expl = f"All {len(age20)} players aged 20 have assists_per_game ≥6.1."
    else:
        viol = age20[~condition]
        expl = f"{len(viol)} player(s) aged 20 have <6.1 assists (values: {viol['assists_per_game'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All forwards older than 30 have points per game less than 21."""
    forwards = df[(df["position"].str.lower() == "forward") & (df["age"] > 30)]
    if forwards.empty:
        return True, "No forwards older than 30, condition vacuously true."
    condition = forwards["points_per_game"] < 21
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} qualifying forwards have points_per_game <21."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate (points: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The guard with the highest points per game scores 25.3 points."""
    guards = df[df["position"].str.lower() == "guard"]
    if guards.empty:
        return False, "No guards in dataset."
    max_pts = guards["points_per_game"].max()
    truth = abs(max_pts - 25.3) < 1e-6
    if truth:
        expl = f"The highest guard points is exactly 25.3."
    else:
        expl = f"The highest guard points is {max_pts}, not 25.3."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one player who averages at least 10 rebounds per game."""
    truth = (df["rebounds_per_game"] >= 10).any()
    if truth:
        player = df[df["rebounds_per_game"] >= 10].iloc[0]
        expl = f"Player {player['player_id']} has {player['rebounds_per_game']} rebounds."
    else:
        expl = "No player reaches 10 rebounds per game."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most forwards (at least 6 of 8) have minutes per game above 28.0."""
    forwards = df[df["position"].str.lower() == "forward"]
    total = len(forwards)
    count = (forwards["minutes_per_game"] > 28.0).sum()
    truth = count >= 6
    expl = f"{count} of {total} forwards have minutes_per_game >28.0."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No guard averages fewer than 1.5 assists per game."""
    guards = df[df["position"].str.lower() == "guard"]
    if guards.empty:
        return True, "No guards in dataset."
    condition = guards["assists_per_game"] >= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists_per_game ≥1.5."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) have <1.5 assists (values: {viol['assists_per_game'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player averages at least 30 minutes per game, then they have at least 12.2 points per game."""
    subset = df[df["minutes_per_game"] >= 30]
    if subset.empty:
        return True, "No player averages ≥30 minutes, condition vacuously true."
    condition = subset["points_per_game"] >= 12.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players with ≥30 minutes have points_per_game ≥12.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) violate (points: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players older than 33 have points per game below 22."""
    older = df[df["age"] > 33]
    if older.empty:
        return True, "No players older than 33."
    condition = older["points_per_game"] < 22
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >33 have points_per_game <22."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} player(s) violate (points: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player who plays center and scores more than 22 points per game."""
    centers = df[df["position"].str.lower() == "center"]
    truth = (centers["points_per_game"] > 22).any()
    if truth:
        player = centers[centers["points_per_game"] > 22].iloc[0]
        expl = f"Center {player['player_id']} scores {player['points_per_game']} points."
    else:
        expl = "No center exceeds 22 points per game."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players (at least 9) have rebounds per game above 5.0."""
    count = (df["rebounds_per_game"] > 5.0).sum()
    truth = count >= 9
    expl = f"{count} players have rebounds_per_game >5.0."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No forward younger than 25 has rebounds per game below 5.0."""
    forwards = df[(df["position"].str.lower() == "forward") & (df["age"] < 25)]
    if forwards.empty:
        return True, "No forward younger than 25."
    condition = forwards["rebounds_per_game"] >= 5.0
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} qualifying forwards have rebounds_per_game ≥5.0."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) have <5.0 rebounds (values: {viol['rebounds_per_game'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players who average more than 7 assists per game are forwards."""
    high_assist = df[df["assists_per_game"] > 7]
    if high_assist.empty:
        return True, "No player averages >7 assists."
    condition = high_assist["position"].str.lower() == "forward"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_assist)} high‑assist players are forwards."
    else:
        viol = high_assist[~condition]
        expl = f"{len(viol)} player(s) with >7 assists are not forwards (positions: {viol['position'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The player with the highest minutes per game is a forward who played 35.9 minutes per game."""
    max_min = df["minutes_per_game"].max()
    top_players = df[df["minutes_per_game"] == max_min]
    if top_players.empty:
        return False, "Dataset empty."
    is_forward = (top_players["position"].str.lower() == "forward").all()
    truth = is_forward and abs(max_min - 35.9) < 1e-6
    if truth:
        expl = f"Highest minutes is 35.9 and belongs to forward(s)."
    else:
        expl = f"Highest minutes = {max_min} (expected 35.9) and forward status = {is_forward}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a player is a guard, then their rebounds per game are at most 11.5."""
    guards = df[df["position"].str.lower() == "guard"]
    if guards.empty:
        return True, "No guards in dataset."
    condition = guards["rebounds_per_game"] <= 11.5
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have rebounds_per_game ≤11.5."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) exceed 11.5 rebounds (values: {viol['rebounds_per_game'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player whose assists per game are between 6 and 7 inclusive."""
    condition = df["assists_per_game"].between(6, 7, inclusive="both")
    truth = condition.any()
    if truth:
        player = df[condition].iloc[0]
        expl = f"Player {player['player_id']} has {player['assists_per_game']} assists."
    else:
        expl = "No player has assists between 6 and 7 inclusive."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most guards (at least 4 of 5) have points per game above 15."""
    guards = df[df["position"].str.lower() == "guard"]
    total = len(guards)
    count = (guards["points_per_game"] > 15).sum()
    truth = count >= 4
    expl = f"{count} of {total} guards have points_per_game >15."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_16.csv")
    # Convert columns to numeric where possible
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors="coerce")
        except Exception:
            pass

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
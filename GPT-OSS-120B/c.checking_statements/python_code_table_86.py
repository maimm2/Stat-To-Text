import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def filter_position(df, pos_keyword):
    return df[df["position"].str.contains(pos_keyword, case=False, na=False)]

def stmt_1(df: pd.DataFrame):
    """1. All guards average at least 27.7 minutes per game."""
    guards = filter_position(df, "guard")
    condition = guards["minutes_per_game"] >= 27.7
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have minutes_per_game ≥ 27.7."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one forward who scored more than 25 points per game."""
    forwards = filter_position(df, "forward")
    condition = forwards["points_per_game"] > 25
    truth = condition.any()
    if truth:
        viol = forwards[condition]
        expl = f"Found {len(viol)} forward(s) with points_per_game > 25."
    else:
        expl = "No forward exceeds 25 points per game."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players average more than 14 points per game."""
    condition = df["points_per_game"] > 14
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of players have points_per_game > 14."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No guard averages fewer than 27 minutes per game."""
    guards = filter_position(df, "guard")
    condition = guards["minutes_per_game"] >= 27
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have minutes_per_game ≥ 27."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) have minutes_per_game < 27 (values: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a forward, then their rebounds per game are at most 9.7."""
    forwards = filter_position(df, "forward")
    condition = forwards["rebounds_per_game"] <= 9.7
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have rebounds_per_game ≤ 9.7."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) exceed 9.7 rebounds (values: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a player is younger than 22, then they have rebounds per game above 7."""
    young = df[df["age"] < 22]
    condition = young["rebounds_per_game"] > 7
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} players younger than 22 have rebounds_per_game > 7."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} young player(s) violate (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All players who play more than 75 games have points per game above 15."""
    high_games = df[df["games_played"] > 75]
    condition = high_games["points_per_game"] > 15
    truth = condition.all()
    if truth:
        expl = f"All {len(high_games)} players with >75 games have points_per_game > 15."
    else:
        viol = high_games[~condition]
        expl = f"{len(viol)} player(s) with >75 games have points_per_game ≤ 15 (values: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one guard with assists per game above 6."""
    guards = filter_position(df, "guard")
    condition = guards["assists_per_game"] > 6
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} guard(s) with assists_per_game > 6."
    else:
        expl = "No guard exceeds 6 assists per game."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The majority of forwards have minutes per game above 30."""
    forwards = filter_position(df, "forward")
    condition = forwards["minutes_per_game"] > 30
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of forwards have minutes_per_game > 30."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No player older than 31 averages fewer than 12 points per game."""
    older = df[df["age"] > 31]
    condition = older["points_per_game"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players older than 31 have points_per_game ≥ 12."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} older player(s) have points_per_game < 12 (values: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a center, then their minutes per game are at least 32."""
    centers = filter_position(df, "center")
    condition = centers["minutes_per_game"] >= 32
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have minutes_per_game ≥ 32."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) have minutes_per_game < 32 (values: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a player has assists per game above 6, then they are either a guard or a forward."""
    high_assist = df[df["assists_per_game"] > 6]
    condition = high_assist["position"].str.contains("guard|forward", case=False, na=False)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_assist)} players with assists > 6 are guard or forward."
    else:
        viol = high_assist[~condition]
        expl = f"{len(viol)} player(s) with assists > 6 are not guard/forward (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All players have games played between 59 and 78."""
    condition = df["games_played"].between(59, 78, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players have games_played within [59,78]."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) outside range (games_played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one player with exactly 36.0 minutes per game."""
    condition = df["minutes_per_game"] == 36.0
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} player(s) with exactly 36.0 minutes per game."
    else:
        expl = "No player has exactly 36.0 minutes per game."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most guards have points per game above 14."""
    guards = filter_position(df, "guard")
    condition = guards["points_per_game"] > 14
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of guards have points_per_game > 14."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No forward has assists per game below 2."""
    forwards = filter_position(df, "forward")
    condition = forwards["assists_per_game"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have assists_per_game ≥ 2."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) have assists_per_game < 2 (values: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player is younger than 25, then they have rebounds per game above 4."""
    young = df[df["age"] < 25]
    condition = young["rebounds_per_game"] > 4
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} players younger than 25 have rebounds_per_game > 4."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} young player(s) violate (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a player averages more than 5 assists per game, then they are not a center."""
    high_assist = df[df["assists_per_game"] > 5]
    condition = ~high_assist["position"].str.contains("center", case=False, na=False)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_assist)} players with assists > 5 are not centers."
    else:
        viol = high_assist[~condition]
        expl = f"{len(viol)} player(s) with assists > 5 are centers (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All players with minutes per game at least 35 have points per game at least 12."""
    mins35 = df[df["minutes_per_game"] >= 35]
    condition = mins35["points_per_game"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(mins35)} players with minutes ≥ 35 have points_per_game ≥ 12."
    else:
        viol = mins35[~condition]
        expl = f"{len(viol)} player(s) violate (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The highest points per game in the table belongs to a forward."""
    max_pts = df["points_per_game"].max()
    top_players = df[df["points_per_game"] == max_pts]
    condition = top_players["position"].str.contains("forward", case=False, na=False).all()
    truth = condition
    if truth:
        expl = f"The top scorer(s) ({len(top_players)}) are forward(s)."
    else:
        expl = f"The top scorer(s) are not forward(s) (positions: {', '.join(top_players['position'].tolist())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_86.csv")
    # Convert numeric columns
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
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
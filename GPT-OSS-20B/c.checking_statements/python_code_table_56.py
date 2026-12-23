import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All centers play at least 62 games."""
    centers = df[df["position"] == "C"]
    condition = centers["games_played"] >= 62
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers play at least 62 games."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All forwards play at least 21 games."""
    forwards = df[df["position"] == "F"]
    condition = forwards["games_played"] >= 21
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards play at least 21 games."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All guards play at least 65 games."""
    guards = df[df["position"] == "G"]
    condition = guards["games_played"] >= 65
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards play at least 65 games."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one player who averages more than 35 minutes per game."""
    condition = df["minutes_per_game"] > 35
    truth = condition.any()
    if truth:
        max_min = df.loc[condition, "minutes_per_game"].max()
        expl = f"At least one player averages {max_min:.2f} minutes per game."
    else:
        expl = "No player averages more than 35 minutes per game."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one player who averages fewer than 12 points per game."""
    condition = df["points_per_game"] < 12
    truth = condition.any()
    if truth:
        min_pts = df.loc[condition, "points_per_game"].min()
        expl = f"At least one player averages {min_pts:.2f} points per game."
    else:
        expl = "No player averages fewer than 12 points per game."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most players average more than 7 rebounds per game."""
    condition = df["rebounds_per_game"] > 7
    majority = condition.mean() > 0.5
    truth = majority
    percent = condition.mean() * 100
    if truth:
        expl = f"{percent:.1f}% of players average more than 7 rebounds per game."
    else:
        expl = f"{percent:.1f}% of players average more than 7 rebounds per game, which is not a majority."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No player averages more than 10 assists per game."""
    condition = df["assists_per_game"] > 10
    truth = not condition.any()
    if truth:
        expl = "No player averages more than 10 assists per game."
    else:
        count = condition.sum()
        expl = f"{count} player(s) average more than 10 assists per game."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All forwards score at least 13 points per game."""
    forwards = df[df["position"] == "F"]
    condition = forwards["points_per_game"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards score at least 13 points per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (points per game: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All guards have 7.2 or fewer assists per game."""
    guards = df[df["position"] == "G"]
    condition = guards["assists_per_game"] <= 7.2
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have 7.2 or fewer assists per game."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate the rule (assists per game: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a player is a center, then they average at least 24.8 minutes per game."""
    centers = df[df["position"] == "C"]
    condition = centers["minutes_per_game"] >= 24.8
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers average at least 24.8 minutes per game."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate the rule (minutes per game: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a player is a forward, then they play at least 63 games."""
    forwards = df[df["position"] == "F"]
    condition = forwards["games_played"] >= 63
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards play at least 63 games."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a player is a guard, then they play at least 65 games."""
    guards = df[df["position"] == "G"]
    condition = guards["games_played"] >= 65
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards play at least 65 games."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No player plays fewer than 62 games."""
    condition = df["games_played"] < 62
    truth = not condition.any()
    if truth:
        expl = "No player plays fewer than 62 games."
    else:
        count = condition.sum()
        expl = f"{count} player(s) play fewer than 62 games."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All players average at least 1.4 assists per game."""
    condition = df["assists_per_game"] >= 1.4
    truth = condition.all()
    if truth:
        expl = "All players average at least 1.4 assists per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) average fewer than 1.4 assists per game."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players average at least 3.5 rebounds per game."""
    condition = df["rebounds_per_game"] >= 3.5
    truth = condition.all()
    if truth:
        expl = "All players average at least 3.5 rebounds per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) average fewer than 3.5 rebounds per game."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who averages more than 20 points per game."""
    condition = df["points_per_game"] > 20
    truth = condition.any()
    if truth:
        max_pts = df.loc[condition, "points_per_game"].max()
        expl = f"At least one player averages {max_pts:.2f} points per game."
    else:
        expl = "No player averages more than 20 points per game."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one player who averages fewer than 4 assists per game."""
    condition = df["assists_per_game"] < 4
    truth = condition.any()
    if truth:
        min_assists = df.loc[condition, "assists_per_game"].min()
        expl = f"At least one player averages {min_assists:.2f} assists per game."
    else:
        expl = "No player averages fewer than 4 assists per game."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players average fewer than 35 minutes per game."""
    condition = df["minutes_per_game"] < 35
    majority = condition.mean() > 0.5
    truth = majority
    percent = condition.mean() * 100
    if truth:
        expl = f"{percent:.1f}% of players average fewer than 35 minutes per game."
    else:
        expl = f"{percent:.1f}% of players average fewer than 35 minutes per game, which is not a majority."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No player averages more than 36 minutes per game."""
    condition = df["minutes_per_game"] > 36
    truth = not condition.any()
    if truth:
        expl = "No player averages more than 36 minutes per game."
    else:
        count = condition.sum()
        expl = f"{count} player(s) average more than 36 minutes per game."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All players average at least 24.8 minutes per game."""
    condition = df["minutes_per_game"] >= 24.8
    truth = condition.all()
    if truth:
        expl = "All players average at least 24.8 minutes per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) average fewer than 24.8 minutes per game."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_56.csv")

    # Convert numeric columns safely.
    for col in df.columns:
        if col not in ["player_id", "position"]:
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
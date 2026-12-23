import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards have points per game less than 26."""
    guard_mask = df["position"].str.lower().isin(["guard", "g"])
    guards = df[guard_mask]
    condition = guards["points_per_game"] < 26
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have points per game < 26."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All forwards have points per game less than 23."""
    forward_mask = df["position"].str.lower().isin(["forward", "f"])
    forwards = df[forward_mask]
    condition = forwards["points_per_game"] < 23
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have points per game < 23."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All centers have rebounds per game less than 11."""
    center_mask = df["position"].str.lower().isin(["center", "c"])
    centers = df[center_mask]
    condition = centers["rebounds_per_game"] < 11
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have rebounds per game < 11."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players have games played over 60."""
    condition = df["games_played"] > 60
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have games played > 60."
    else:
        expl = f"Only {proportion*100:.1f}% of players have games played > 60."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player has assists per game over 8."""
    condition = df["assists_per_game"] <= 8
    truth = condition.all()
    if truth:
        expl = "All players have assists per game <= 8."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) violate the rule (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a player is a guard, then minutes per game is less than 33."""
    guard_mask = df["position"].str.lower().isin(["guard", "g"])
    guards = df[guard_mask]
    condition = guards["minutes_per_game"] < 33
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have minutes per game < 33."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a player is a forward, then rebounds per game is at least 4."""
    forward_mask = df["position"].str.lower().isin(["forward", "f"])
    forwards = df[forward_mask]
    condition = forwards["rebounds_per_game"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have rebounds per game >= 4."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a center, then points per game is at least 14."""
    center_mask = df["position"].str.lower().isin(["center", "c"])
    centers = df[center_mask]
    condition = centers["points_per_game"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have points per game >= 14."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one player with minutes per game over 35."""
    condition = df["minutes_per_game"] > 35
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} player(s) have minutes per game > 35."
    else:
        expl = "No player has minutes per game > 35."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one player with assists per game less than 2."""
    condition = df["assists_per_game"] < 2
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} player(s) have assists per game < 2."
    else:
        expl = "No player has assists per game < 2."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No player has rebounds per game over 12."""
    condition = df["rebounds_per_game"] <= 12
    truth = condition.all()
    if truth:
        expl = "All players have rebounds per game <= 12."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players with age 34 have points per game less than 21."""
    age34 = df[df["age"] == 34]
    if age34.empty:
        truth = True
        expl = "No players with age 34, statement holds vacuously."
    else:
        condition = age34["points_per_game"] < 21
        truth = condition.all()
        if truth:
            expl = f"All {len(age34)} players aged 34 have points per game < 21."
        else:
            viol = age34[~condition]
            expl = f"{len(viol)} player(s) aged 34 violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players have points per game above 15."""
    condition = df["points_per_game"] > 15
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have points per game > 15."
    else:
        expl = f"Only {proportion*100:.1f}% of players have points per game > 15."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All players with age 20 have rebounds per game less than 7."""
    age20 = df[df["age"] == 20]
    if age20.empty:
        truth = True
        expl = "No players with age 20, statement holds vacuously."
    else:
        condition = age20["rebounds_per_game"] < 7
        truth = condition.all()
        if truth:
            expl = f"All {len(age20)} players aged 20 have rebounds per game < 7."
        else:
            viol = age20[~condition]
            expl = f"{len(viol)} player(s) aged 20 violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with age 20 have games played over 60."""
    age20 = df[df["age"] == 20]
    if age20.empty:
        truth = True
        expl = "No players with age 20, statement holds vacuously."
    else:
        condition = age20["games_played"] > 60
        truth = condition.all()
        if truth:
            expl = f"All {len(age20)} players aged 20 have games played > 60."
        else:
            viol = age20[~condition]
            expl = f"{len(viol)} player(s) aged 20 violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players with age 20 have minutes per game less than 30."""
    age20 = df[df["age"] == 20]
    if age20.empty:
        truth = True
        expl = "No players with age 20, statement holds vacuously."
    else:
        condition = age20["minutes_per_game"] < 30
        truth = condition.all()
        if truth:
            expl = f"All {len(age20)} players aged 20 have minutes per game < 30."
        else:
            viol = age20[~condition]
            expl = f"{len(viol)} player(s) aged 20 violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players with minutes per game over 35 have points per game over 18."""
    over35 = df[df["minutes_per_game"] > 35]
    if over35.empty:
        truth = True
        expl = "No players with minutes per game > 35, statement holds vacuously."
    else:
        condition = over35["points_per_game"] > 18
        truth = condition.all()
        if truth:
            expl = f"All {len(over35)} players with minutes > 35 have points per game > 18."
        else:
            viol = over35[~condition]
            expl = f"{len(viol)} player(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players with points per game over 25 have rebounds per game less than 7."""
    over25 = df[df["points_per_game"] > 25]
    if over25.empty:
        truth = True
        expl = "No players with points per game > 25, statement holds vacuously."
    else:
        condition = over25["rebounds_per_game"] < 7
        truth = condition.all()
        if truth:
            expl = f"All {len(over25)} players with points > 25 have rebounds per game < 7."
        else:
            viol = over25[~condition]
            expl = f"{len(viol)} player(s) violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All players with points per game over 25 have minutes per game over 30."""
    over25 = df[df["points_per_game"] > 25]
    if over25.empty:
        truth = True
        expl = "No players with points per game > 25, statement holds vacuously."
    else:
        condition = over25["minutes_per_game"] > 30
        truth = condition.all()
        if truth:
            expl = f"All {len(over25)} players with points > 25 have minutes per game > 30."
        else:
            viol = over25[~condition]
            expl = f"{len(viol)} player(s) violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All players with points per game over 25 have games played over 70."""
    over25 = df[df["points_per_game"] > 25]
    if over25.empty:
        truth = True
        expl = "No players with points per game > 25, statement holds vacuously."
    else:
        condition = over25["games_played"] > 70
        truth = condition.all()
        if truth:
            expl = f"All {len(over25)} players with points > 25 have games played > 70."
        else:
            viol = over25[~condition]
            expl = f"{len(viol)} player(s) violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_16.csv")

    # Convert numeric columns safely.
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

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
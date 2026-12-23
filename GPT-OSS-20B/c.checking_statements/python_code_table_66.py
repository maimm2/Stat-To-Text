import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All centers average more than 18 points per game."""
    centers = df[df["position"] == "C"]
    condition = centers["points_per_game"] > 18
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers average > 18 points per game."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All guards average more than 6 assists per game."""
    guards = df[df["position"] == "G"]
    condition = guards["assists_per_game"] > 6
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards average > 6 assists per game."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate the rule (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All forwards average more than 7 rebounds per game."""
    forwards = df[df["position"] == "F"]
    condition = forwards["rebounds_per_game"] > 7
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards average > 7 rebounds per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players in the table average more than 15 points per game."""
    condition = df["points_per_game"] > 15
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players average > 15 points per game."
    else:
        expl = f"Only {proportion*100:.1f}% of players average > 15 points per game."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most players in the table average more than 5 assists per game."""
    condition = df["assists_per_game"] > 5
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players average > 5 assists per game."
    else:
        expl = f"Only {proportion*100:.1f}% of players average > 5 assists per game."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most players in the table average more than 6 rebounds per game."""
    condition = df["rebounds_per_game"] > 6
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players average > 6 rebounds per game."
    else:
        expl = f"Only {proportion*100:.1f}% of players average > 6 rebounds per game."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No player has fewer than 24 minutes per game."""
    condition = df["minutes_per_game"] >= 24
    truth = condition.all()
    if truth:
        expl = "All players have at least 24 minutes per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players have < 24 minutes per game (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All players are at least 20 years old."""
    condition = df["age"] >= 20
    truth = condition.all()
    if truth:
        expl = "All players are at least 20 years old."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players are younger than 20 (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All players have played at least 59 games."""
    condition = df["games_played"] >= 59
    truth = condition.all()
    if truth:
        expl = "All players have played at least 59 games."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players have played fewer than 59 games (games: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players have points per game between 14.1 and 24.0."""
    condition = df["points_per_game"].between(14.1, 24.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All players have points per game between 14.1 and 24.0."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the range (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All players have assists per game between 1.8 and 7.4."""
    condition = df["assists_per_game"].between(1.8, 7.4, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All players have assists per game between 1.8 and 7.4."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the range (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players have rebounds per game between 3.1 and 9.2."""
    condition = df["rebounds_per_game"].between(3.1, 9.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All players have rebounds per game between 3.1 and 9.2."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the range (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All forwards average more than 14 points per game."""
    forwards = df[df["position"] == "F"]
    condition = forwards["points_per_game"] > 14
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards average > 14 points per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All centers average at least 14.5 points per game."""
    centers = df[df["position"] == "C"]
    condition = centers["points_per_game"] >= 14.5
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers average >= 14.5 points per game."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All guards average more than 4.5 assists per game."""
    guards = df[df["position"] == "G"]
    condition = guards["assists_per_game"] > 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards average > 4.5 assists per game."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate the rule (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players who average more than 34 minutes per game are centers."""
    high_min = df[df["minutes_per_game"] > 34]
    condition = high_min["position"] == "C"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_min)} players with >34 minutes per game are centers."
    else:
        viol = high_min[~condition]
        expl = f"{len(viol)} players with >34 minutes per game are not centers (positions: {', '.join(map(str, viol['position'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players who average more than 23 points per game are centers."""
    high_pts = df[df["points_per_game"] > 23]
    condition = high_pts["position"] == "C"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pts)} players with >23 points per game are centers."
    else:
        viol = high_pts[~condition]
        expl = f"{len(viol)} players with >23 points per game are not centers (positions: {', '.join(map(str, viol['position'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players who average more than 7 assists per game are forwards or guards."""
    high_ast = df[df["assists_per_game"] > 7]
    condition = high_ast["position"].isin(["F", "G"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ast)} players with >7 assists per game are forwards or guards."
    else:
        viol = high_ast[~condition]
        expl = f"{len(viol)} players with >7 assists per game are not forwards or guards (positions: {', '.join(map(str, viol['position'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All players who average more than 9 rebounds per game are forwards."""
    high_reb = df[df["rebounds_per_game"] > 9]
    condition = high_reb["position"] == "F"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_reb)} players with >9 rebounds per game are forwards."
    else:
        viol = high_reb[~condition]
        expl = f"{len(viol)} players with >9 rebounds per game are not forwards (positions: {', '.join(map(str, viol['position'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All players who are 32 years old average more than 14 points per game."""
    age32 = df[df["age"] == 32]
    if age32.empty:
        truth = True
        expl = "No 32-year-old players in the dataset; statement vacuously true."
    else:
        condition = age32["points_per_game"] > 14
        truth = condition.all()
        if truth:
            expl = f"All {len(age32)} 32-year-old players average > 14 points per game."
        else:
            viol = age32[~condition]
            expl = f"{len(viol)} 32-year-old players violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_66.csv")

    # Standardize position to single letter
    df["position"] = df["position"].str.upper()

    # Convert numeric columns safely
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
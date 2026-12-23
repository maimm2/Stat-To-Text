import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All forwards play at least 25.3 minutes per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["minutes_per_game"] >= 25.3
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have minutes >= 25.3."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No center averages fewer than 5.7 assists per game."""
    centers = df[df["position"].str.lower() == "center"]
    condition = centers["assists_per_game"] >= 5.7
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have assists >= 5.7."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The player with the highest points per game (22.8) is a forward aged 30."""
    max_pts = df["points_per_game"].max()
    player = df[df["points_per_game"] == max_pts]
    truth = (abs(max_pts - 22.8) < 1e-6) and (player["position"].str.lower().eq("forward").any()) and (player["age"].eq(30).any())
    if truth:
        expl = f"Highest points = {max_pts} belongs to a forward aged 30."
    else:
        expl = f"Highest points = {max_pts} (expected 22.8) or player not a forward aged 30."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most guards average more than 15 points per game."""
    guards = df[df["position"].str.lower() == "guard"]
    if len(guards) == 0:
        return False, "No guards in dataset."
    condition = guards["points_per_game"] > 15
    truth = condition.mean() > 0.5
    expl = f"{condition.mean()*100:.1f}% of guards have >15 pts."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All players aged 30 or older play at least 29 minutes per game."""
    older = df[df["age"] >= 30]
    condition = older["minutes_per_game"] >= 29
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players age>=30 have minutes >=29."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} players age>=30 violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There is at least one guard whose rebounds per game are below 5."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["rebounds_per_game"] < 5
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} guard(s) with rebounds <5."
    else:
        expl = "No guard has rebounds <5."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No forward averages more than 7.2 assists per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["assists_per_game"] <= 7.2
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have assists <=7.2."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The player with the most rebounds per game (11.2) is a center aged 29."""
    max_reb = df["rebounds_per_game"].max()
    player = df[df["rebounds_per_game"] == max_reb]
    truth = (abs(max_reb - 11.2) < 1e-6) and (player["position"].str.lower().eq("center").any()) and (player["age"].eq(29).any())
    if truth:
        expl = f"Highest rebounds = {max_reb} belongs to a center aged 29."
    else:
        expl = f"Highest rebounds = {max_reb} (expected 11.2) or player not a center aged 29."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Every player who averages more than 33 minutes per game records no more than 7.2 assists per game."""
    high_min = df[df["minutes_per_game"] > 33]
    condition = high_min["assists_per_game"] <= 7.2
    truth = condition.all()
    if truth:
        expl = f"All {len(high_min)} players with >33 minutes have assists <=7.2."
    else:
        viol = high_min[~condition]
        expl = f"{len(viol)} players violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players younger than 25 score between 11 and 17 points per game."""
    younger = df[df["age"] < 25]
    condition = younger["points_per_game"].between(11, 17, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(younger)} players age<25 have points between 11 and 17."
    else:
        viol = younger[~condition]
        expl = f"{len(viol)} players violate (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a center with rebounds per game above 9.0."""
    centers = df[df["position"].str.lower() == "center"]
    truth = (centers["rebounds_per_game"] > 9.0).any()
    if truth:
        expl = f"At least one center has rebounds >9.0."
    else:
        expl = "No center has rebounds >9.0."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No guard averages more than 7.0 assists per game."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["assists_per_game"] <= 7.0
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists <=7.0."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Forwards have an average points per game exceeding 17."""
    forwards = df[df["position"].str.lower() == "forward"]
    avg_pts = forwards["points_per_game"].mean()
    truth = avg_pts > 17
    expl = f"Average points for forwards = {avg_pts:.2f}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Any player who averages at least 10 rebounds per game is either a center or a forward."""
    high_reb = df[df["rebounds_per_game"] >= 10]
    allowed = high_reb["position"].str.lower().isin(["center", "forward"])
    truth = allowed.all()
    if truth:
        expl = f"All {len(high_reb)} players with rebounds >=10 are center or forward."
    else:
        viol = high_reb[~allowed]
        expl = f"{len(viol)} players violate (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There is a player aged 28 who scores more than 16 points per game."""
    condition = (df["age"] == 28) & (df["points_per_game"] > 16)
    truth = condition.any()
    if truth:
        expl = f"At least one player age 28 has points >16."
    else:
        expl = "No player age 28 with points >16."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No player older than 32 averages fewer than 2.1 assists per game."""
    older = df[df["age"] > 32]
    condition = older["assists_per_game"] >= 2.1
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players age>32 have assists >=2.1."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} players violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most forwards have rebounds per game above 5.0."""
    forwards = df[df["position"].str.lower() == "forward"]
    if len(forwards) == 0:
        return False, "No forwards in dataset."
    condition = forwards["rebounds_per_game"] > 5.0
    truth = condition.mean() > 0.5
    expl = f"{condition.mean()*100:.1f}% of forwards have rebounds >5.0."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Every player with points per game above 22 also has minutes per game above 33."""
    high_pts = df[df["points_per_game"] > 22]
    condition = high_pts["minutes_per_game"] > 33
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pts)} players with >22 pts have minutes >33."
    else:
        viol = high_pts[~condition]
        expl = f"{len(viol)} players violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There is at least one player whose assists per game equal 7.2."""
    truth = (df["assists_per_game"] == 7.2).any()
    if truth:
        expl = "At least one player has assists = 7.2."
    else:
        expl = "No player has assists = 7.2."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No player who has played fewer than 60 games averages under 26.7 minutes per game."""
    few_games = df[df["games_played"] < 60]
    condition = few_games["minutes_per_game"] >= 26.7
    truth = condition.all()
    if truth:
        expl = f"All {len(few_games)} players with <60 games have minutes >=26.7."
    else:
        viol = few_games[~condition]
        expl = f"{len(viol)} players violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_46.csv")
    # Convert numeric columns
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        if col in df.columns:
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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All centers play at least 58 games."""
    centers = df[df['position'].str.lower().isin(['c', 'center'])]
    condition = centers['games_played'] >= 58
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers play at least 58 games."
    else:
        viol = centers[~condition]
        ages = viol['games_played'].tolist()
        expl = f"{len(viol)} centers violate the rule (games played: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All forwards have points per game of at least 14.4."""
    forwards = df[df['position'].str.lower().isin(['f', 'forward'])]
    condition = forwards['points_per_game'] >= 14.4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have points per game ≥ 14.4."
    else:
        viol = forwards[~condition]
        pts = viol['points_per_game'].tolist()
        expl = f"{len(viol)} forwards violate the rule (points per game: {', '.join(map(str, pts))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All guards have assists per game of at least 5.2."""
    guards = df[df['position'].str.lower().isin(['g', 'guard'])]
    condition = guards['assists_per_game'] >= 5.2
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists per game ≥ 5.2."
    else:
        viol = guards[~condition]
        assists = viol['assists_per_game'].tolist()
        expl = f"{len(viol)} guards violate the rule (assists per game: {', '.join(map(str, assists))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one player with more than 35 minutes per game."""
    condition = df['minutes_per_game'] > 35
    truth = condition.any()
    if truth:
        sample = df[condition].iloc[0]
        expl = f"Player {sample['player_id']} has {sample['minutes_per_game']} minutes per game."
    else:
        expl = "No player has more than 35 minutes per game."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most players have rebounds per game less than 10."""
    condition = df['rebounds_per_game'] < 10
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have rebounds per game < 10."
    else:
        expl = f"Only {proportion*100:.1f}% of players have rebounds per game < 10."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No player has assists per game greater than 6.7."""
    condition = df['assists_per_game'] <= 6.7
    truth = condition.all()
    if truth:
        expl = "All players have assists per game ≤ 6.7."
    else:
        viol = df[~condition]
        assists = viol['assists_per_game'].tolist()
        expl = f"{len(viol)} players violate the rule (assists per game: {', '.join(map(str, assists))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a player is a center, then their age is between 20 and 28."""
    centers = df[df['position'].str.lower().isin(['c', 'center'])]
    condition = centers['age'].between(20, 28, inclusive='both')
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have age between 20 and 28."
    else:
        viol = centers[~condition]
        ages = viol['age'].tolist()
        expl = f"{len(viol)} centers violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a forward, then their minutes per game are at most 35.6."""
    forwards = df[df['position'].str.lower().isin(['f', 'forward'])]
    condition = forwards['minutes_per_game'] <= 35.6
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have minutes per game ≤ 35.6."
    else:
        viol = forwards[~condition]
        mins = viol['minutes_per_game'].tolist()
        expl = f"{len(viol)} forwards violate the rule (minutes per game: {', '.join(map(str, mins))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most guards have minutes per game greater than 30."""
    guards = df[df['position'].str.lower().isin(['g', 'guard'])]
    condition = guards['minutes_per_game'] > 30
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of guards have minutes per game > 30."
    else:
        expl = f"Only {proportion*100:.1f}% of guards have minutes per game > 30."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one player with assists per game greater than 6.5."""
    condition = df['assists_per_game'] > 6.5
    truth = condition.any()
    if truth:
        sample = df[condition].iloc[0]
        expl = f"Player {sample['player_id']} has {sample['assists_per_game']} assists per game."
    else:
        expl = "No player has assists per game > 6.5."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All players with age over 30 have points per game at least 20."""
    over30 = df[df['age'] > 30]
    condition = over30['points_per_game'] >= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(over30)} players over 30 have points per game ≥ 20."
    else:
        viol = over30[~condition]
        pts = viol['points_per_game'].tolist()
        expl = f"{len(viol)} players over 30 violate the rule (points per game: {', '.join(map(str, pts))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player has rebounds per game less than 3.4."""
    condition = df['rebounds_per_game'] >= 3.4
    truth = condition.all()
    if truth:
        expl = "All players have rebounds per game ≥ 3.4."
    else:
        viol = df[~condition]
        rebounds = viol['rebounds_per_game'].tolist()
        expl = f"{len(viol)} players violate the rule (rebounds per game: {', '.join(map(str, rebounds))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a player has more than 70 games played, then their age is at most 33."""
    many_games = df[df['games_played'] > 70]
    condition = many_games['age'] <= 33
    truth = condition.all()
    if truth:
        expl = f"All {len(many_games)} players with >70 games have age ≤ 33."
    else:
        viol = many_games[~condition]
        ages = viol['age'].tolist()
        expl = f"{len(viol)} players violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players have points per game less than 25."""
    condition = df['points_per_game'] < 25
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have points per game < 25."
    else:
        expl = f"Only {proportion*100:.1f}% of players have points per game < 25."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a guard, then their rebounds per game are at least 4.5."""
    guards = df[df['position'].str.lower().isin(['g', 'guard'])]
    condition = guards['rebounds_per_game'] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have rebounds per game ≥ 4.5."
    else:
        viol = guards[~condition]
        rebounds = viol['rebounds_per_game'].tolist()
        expl = f"{len(viol)} guards violate the rule (rebounds per game: {', '.join(map(str, rebounds))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one forward with rebounds per game greater than 10."""
    forwards = df[df['position'].str.lower().isin(['f', 'forward'])]
    condition = forwards['rebounds_per_game'] > 10
    truth = condition.any()
    if truth:
        sample = forwards[condition].iloc[0]
        expl = f"Forward {sample['player_id']} has {sample['rebounds_per_game']} rebounds per game."
    else:
        expl = "No forward has rebounds per game > 10."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most players have minutes per game less than 35."""
    condition = df['minutes_per_game'] < 35
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have minutes per game < 35."
    else:
        expl = f"Only {proportion*100:.1f}% of players have minutes per game < 35."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No player has points per game less than 13.5."""
    condition = df['points_per_game'] >= 13.5
    truth = condition.all()
    if truth:
        expl = "All players have points per game ≥ 13.5."
    else:
        viol = df[~condition]
        pts = viol['points_per_game'].tolist()
        expl = f"{len(viol)} players violate the rule (points per game: {', '.join(map(str, pts))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All centers have minutes per game of at least 24.8."""
    centers = df[df['position'].str.lower().isin(['c', 'center'])]
    condition = centers['minutes_per_game'] >= 24.8
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have minutes per game ≥ 24.8."
    else:
        viol = centers[~condition]
        mins = viol['minutes_per_game'].tolist()
        expl = f"{len(viol)} centers violate the rule (minutes per game: {', '.join(map(str, mins))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most players have assists per game less than 6.5."""
    condition = df['assists_per_game'] < 6.5
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of players have assists per game < 6.5."
    else:
        expl = f"Only {proportion*100:.1f}% of players have assists per game < 6.5."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_6.csv")

    # Convert numeric columns safely
    numeric_cols = ['age', 'games_played', 'minutes_per_game', 'points_per_game', 'assists_per_game', 'rebounds_per_game']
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
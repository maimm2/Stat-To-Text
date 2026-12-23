import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards have points per game greater than 10."""
    guards = df['position'].str.lower().isin(['guard', 'g'])
    condition = df.loc[guards, 'points_per_game'] > 10
    truth = condition.all()
    if truth:
        expl = f"All {guards.sum()} guards have points per game > 10."
    else:
        viol = df.loc[guards & ~condition]
        expl = f"{len(viol)} guard(s) violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All players aged 34 play more than 31 minutes per game."""
    aged_34 = df['age'] == 34
    condition = df.loc[aged_34, 'minutes_per_game'] > 31
    truth = condition.all()
    if truth:
        expl = f"All {aged_34.sum()} players aged 34 play > 31 minutes per game."
    else:
        viol = df.loc[aged_34 & ~condition]
        expl = f"{len(viol)} player(s) aged 34 play <= 31 minutes per game."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one guard with assists per game greater than 7."""
    guards = df['position'].str.lower().isin(['guard', 'g'])
    condition = df.loc[guards, 'assists_per_game'] > 7
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} guard(s) with assists per game > 7."
    else:
        expl = "No guard has assists per game > 7."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one forward with rebounds per game greater than 11."""
    forwards = df['position'].str.lower().isin(['forward', 'f'])
    condition = df.loc[forwards, 'rebounds_per_game'] > 11
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} forward(s) with rebounds per game > 11."
    else:
        expl = "No forward has rebounds per game > 11."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most players have played more than 65 games."""
    condition = df['games_played'] > 65
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of players have > 65 games."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of players have > 65 games."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No player has assists per game less than 1.5."""
    condition = df['assists_per_game'] >= 1.5
    truth = condition.all()
    if truth:
        expl = "All players have assists per game >= 1.5."
    else:
        viol = df.loc[~condition]
        expl = f"{len(viol)} player(s) have assists per game < 1.5."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a player is a guard and has points per game greater than 20, then they have minutes per game greater than 30."""
    guards = df['position'].str.lower().isin(['guard', 'g'])
    condition = df.loc[guards & (df['points_per_game'] > 20), 'minutes_per_game'] > 30
    truth = condition.all()
    if truth:
        expl = "All guards with points > 20 have minutes > 30."
    else:
        viol = df.loc[guards & (df['points_per_game'] > 20) & ~condition]
        expl = f"{len(viol)} guard(s) with points > 20 have minutes <= 30."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player is a forward and has rebounds per game greater than 9, then they have points per game less than 17."""
    forwards = df['position'].str.lower().isin(['forward', 'f'])
    condition = df.loc[forwards & (df['rebounds_per_game'] > 9), 'points_per_game'] < 17
    truth = condition.all()
    if truth:
        expl = "All forwards with rebounds > 9 have points < 17."
    else:
        viol = df.loc[forwards & (df['rebounds_per_game'] > 9) & ~condition]
        expl = f"{len(viol)} forward(s) with rebounds > 9 have points >= 17."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All centers have rebounds per game at least 4.5."""
    centers = df['position'].str.lower().isin(['center', 'c'])
    condition = df.loc[centers, 'rebounds_per_game'] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {centers.sum()} centers have rebounds >= 4.5."
    else:
        viol = df.loc[centers & ~condition]
        expl = f"{len(viol)} center(s) have rebounds < 4.5."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one player with minutes per game greater than 35."""
    condition = df['minutes_per_game'] > 35
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} player(s) with minutes per game > 35."
    else:
        expl = "No player has minutes per game > 35."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most guards have assists per game greater than 3.5."""
    guards = df['position'].str.lower().isin(['guard', 'g'])
    condition = df.loc[guards, 'assists_per_game'] > 3.5
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of guards have assists > 3.5."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of guards have assists > 3.5."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players with points per game greater than 20 have minutes per game greater than 30."""
    condition = df.loc[df['points_per_game'] > 20, 'minutes_per_game'] > 30
    truth = condition.all()
    if truth:
        expl = "All players with points > 20 have minutes > 30."
    else:
        viol = df.loc[(df['points_per_game'] > 20) & ~condition]
        expl = f"{len(viol)} player(s) with points > 20 have minutes <= 30."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one player with rebounds per game greater than 10."""
    condition = df['rebounds_per_game'] > 10
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} player(s) with rebounds > 10."
    else:
        expl = "No player has rebounds > 10."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players have assists per game less than 6.5."""
    condition = df['assists_per_game'] < 6.5
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of players have assists < 6.5."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of players have assists < 6.5."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a center and has points per game less than 20, then they have assists per game greater than 5."""
    centers = df['position'].str.lower().isin(['center', 'c'])
    condition = df.loc[centers & (df['points_per_game'] < 20), 'assists_per_game'] > 5
    truth = condition.all()
    if truth:
        expl = "All centers with points < 20 have assists > 5."
    else:
        viol = df.loc[centers & (df['points_per_game'] < 20) & ~condition]
        expl = f"{len(viol)} center(s) with points < 20 have assists <= 5."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players with minutes per game greater than 30 have points per game greater than 10."""
    condition = df.loc[df['minutes_per_game'] > 30, 'points_per_game'] > 10
    truth = condition.all()
    if truth:
        expl = "All players with minutes > 30 have points > 10."
    else:
        viol = df.loc[(df['minutes_per_game'] > 30) & ~condition]
        expl = f"{len(viol)} player(s) with minutes > 30 have points <= 10."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one guard with rebounds per game greater than 10."""
    guards = df['position'].str.lower().isin(['guard', 'g'])
    condition = df.loc[guards, 'rebounds_per_game'] > 10
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} guard(s) with rebounds > 10."
    else:
        expl = "No guard has rebounds > 10."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players have points per game less than 20."""
    condition = df['points_per_game'] < 20
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of players have points < 20."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of players have points < 20."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a player is a forward and has minutes per game less than 30, then they have points per game less than 15."""
    forwards = df['position'].str.lower().isin(['forward', 'f'])
    condition = df.loc[forwards & (df['minutes_per_game'] < 30), 'points_per_game'] < 15
    truth = condition.all()
    if truth:
        expl = "All forwards with minutes < 30 have points < 15."
    else:
        viol = df.loc[forwards & (df['minutes_per_game'] < 30) & ~condition]
        expl = f"{len(viol)} forward(s) with minutes < 30 have points >= 15."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All players with rebounds per game greater than 10 have points per game less than 25."""
    condition = df.loc[df['rebounds_per_game'] > 10, 'points_per_game'] < 25
    truth = condition.all()
    if truth:
        expl = "All players with rebounds > 10 have points < 25."
    else:
        viol = df.loc[(df['rebounds_per_game'] > 10) & ~condition]
        expl = f"{len(viol)} player(s) with rebounds > 10 have points >= 25."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_96.csv")

    # Convert numeric columns
    for col in df.columns:
        if col not in ['player_id', 'position']:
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
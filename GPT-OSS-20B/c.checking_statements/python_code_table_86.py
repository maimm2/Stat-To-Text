import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards have points per game between 12.0 and 23.8."""
    guards = df[df["position"] == "Guard"]
    condition = guards["points_per_game"].between(12.0, 23.8, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have points per game between 12.0 and 23.8."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All forwards have minutes per game at least 25.0."""
    forwards = df[df["position"] == "Forward"]
    condition = forwards["minutes_per_game"] >= 25.0
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have minutes per game >= 25.0."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All centers have rebounds per game at least 5.4."""
    centers = df[df["position"] == "Center"]
    condition = centers["rebounds_per_game"] >= 5.4
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have rebounds per game >= 5.4."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The player with the highest points per game is a forward."""
    max_ppg = df["points_per_game"].max()
    top_players = df[df["points_per_game"] == max_ppg]
    truth = (top_players["position"] == "Forward").all()
    if truth:
        expl = f"All {len(top_players)} top point scorer(s) are forwards."
    else:
        viol = top_players[~(top_players["position"] == "Forward")]
        expl = f"{len(viol)} top point scorer(s) are not forwards."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The player with the lowest assists per game is a guard."""
    min_ast = df["assists_per_game"].min()
    bottom_players = df[df["assists_per_game"] == min_ast]
    truth = (bottom_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(bottom_players)} lowest assist player(s) are guards."
    else:
        viol = bottom_players[~(bottom_players["position"] == "Guard")]
        expl = f"{len(viol)} lowest assist player(s) are not guards."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most players have games played over 60."""
    over_60 = df[df["games_played"] > 60]
    truth = len(over_60) > len(df) / 2
    if truth:
        expl = f"{len(over_60)} out of {len(df)} players have games played > 60."
    else:
        expl = f"Only {len(over_60)} out of {len(df)} players have games played > 60."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All players with age 32 have points per game at least 12.0."""
    age32 = df[df["age"] == 32]
    condition = age32["points_per_game"] >= 12.0
    truth = condition.all()
    if truth:
        expl = f"All {len(age32)} players aged 32 have points per game >= 12.0."
    else:
        viol = age32[~condition]
        expl = f"{len(viol)} player(s) aged 32 violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The average points per game for guards is higher than for forwards."""
    guard_avg = df[df["position"] == "Guard"]["points_per_game"].mean()
    forward_avg = df[df["position"] == "Forward"]["points_per_game"].mean()
    truth = guard_avg > forward_avg
    if truth:
        expl = f"Guard avg PPG {guard_avg:.2f} > Forward avg PPG {forward_avg:.2f}."
    else:
        expl = f"Guard avg PPG {guard_avg:.2f} <= Forward avg PPG {forward_avg:.2f}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The average rebounds per game for guards is higher than for forwards."""
    guard_avg = df[df["position"] == "Guard"]["rebounds_per_game"].mean()
    forward_avg = df[df["position"] == "Forward"]["rebounds_per_game"].mean()
    truth = guard_avg > forward_avg
    if truth:
        expl = f"Guard avg RPG {guard_avg:.2f} > Forward avg RPG {forward_avg:.2f}."
    else:
        expl = f"Guard avg RPG {guard_avg:.2f} <= Forward avg RPG {forward_avg:.2f}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The player with the highest assists per game is a guard."""
    max_ast = df["assists_per_game"].max()
    top_players = df[df["assists_per_game"] == max_ast]
    truth = (top_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(top_players)} top assist player(s) are guards."
    else:
        viol = top_players[~(top_players["position"] == "Guard")]
        expl = f"{len(viol)} top assist player(s) are not guards."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The player with the lowest rebounds per game is a guard."""
    min_rpg = df["rebounds_per_game"].min()
    bottom_players = df[df["rebounds_per_game"] == min_rpg]
    truth = (bottom_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(bottom_players)} lowest rebound player(s) are guards."
    else:
        viol = bottom_players[~(bottom_players["position"] == "Guard")]
        expl = f"{len(viol)} lowest rebound player(s) are not guards."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players with games played over 70 have minutes per game at least 31.0."""
    over_70 = df[df["games_played"] > 70]
    condition = over_70["minutes_per_game"] >= 31.0
    truth = condition.all()
    if truth:
        expl = f"All {len(over_70)} players with games played > 70 have minutes per game >= 31.0."
    else:
        viol = over_70[~condition]
        expl = f"{len(viol)} player(s) with games played > 70 violate the rule."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The player with the highest minutes per game is a guard."""
    max_min = df["minutes_per_game"].max()
    top_players = df[df["minutes_per_game"] == max_min]
    truth = (top_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(top_players)} top minutes player(s) are guards."
    else:
        viol = top_players[~(top_players["position"] == "Guard")]
        expl = f"{len(viol)} top minutes player(s) are not guards."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The player with the lowest minutes per game is a forward."""
    min_min = df["minutes_per_game"].min()
    bottom_players = df[df["minutes_per_game"] == min_min]
    truth = (bottom_players["position"] == "Forward").all()
    if truth:
        expl = f"All {len(bottom_players)} lowest minutes player(s) are forwards."
    else:
        viol = bottom_players[~(bottom_players["position"] == "Forward")]
        expl = f"{len(viol)} lowest minutes player(s) are not forwards."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with points per game above 20 have assists per game at least 3.1."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["assists_per_game"] >= 3.1
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with PPG > 20 have assists >= 3.1."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with PPG > 20 violate the rule."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The player with the highest rebounds per game is a guard."""
    max_rpg = df["rebounds_per_game"].max()
    top_players = df[df["rebounds_per_game"] == max_rpg]
    truth = (top_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(top_players)} top rebound player(s) are guards."
    else:
        viol = top_players[~(top_players["position"] == "Guard")]
        expl = f"{len(viol)} top rebound player(s) are not guards."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The player with the lowest points per game is a guard."""
    min_ppg = df["points_per_game"].min()
    bottom_players = df[df["points_per_game"] == min_ppg]
    truth = (bottom_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(bottom_players)} lowest point player(s) are guards."
    else:
        viol = bottom_players[~(bottom_players["position"] == "Guard")]
        expl = f"{len(viol)} lowest point player(s) are not guards."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The player with the highest games played is a guard."""
    max_gp = df["games_played"].max()
    top_players = df[df["games_played"] == max_gp]
    truth = (top_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(top_players)} top games played player(s) are guards."
    else:
        viol = top_players[~(top_players["position"] == "Guard")]
        expl = f"{len(viol)} top games played player(s) are not guards."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The player with the lowest games played is a guard."""
    min_gp = df["games_played"].min()
    bottom_players = df[df["games_played"] == min_gp]
    truth = (bottom_players["position"] == "Guard").all()
    if truth:
        expl = f"All {len(bottom_players)} lowest games played player(s) are guards."
    else:
        viol = bottom_players[~(bottom_players["position"] == "Guard")]
        expl = f"{len(viol)} lowest games played player(s) are not guards."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The player with the highest points per game among forwards is a forward."""
    forwards = df[df["position"] == "Forward"]
    if forwards.empty:
        return False, "No forwards in dataset."
    max_ppg = forwards["points_per_game"].max()
    top_players = forwards[forwards["points_per_game"] == max_ppg]
    truth = (top_players["position"] == "Forward").all()
    if truth:
        expl = f"All {len(top_players)} top forward point scorer(s) are forwards."
    else:
        viol = top_players[~(top_players["position"] == "Forward")]
        expl = f"{len(viol)} top forward point scorer(s) are not forwards."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_86.csv")

    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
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
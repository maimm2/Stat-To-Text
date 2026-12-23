import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All forwards average at least 14.4 points per game."""
    forwards = df[df["position"] == "forward"]
    condition = forwards["points_per_game"] >= 14.4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have ≥14.4 PPG."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate (PPG: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. The highest assists per game (6.7) is recorded by a 21-year-old forward."""
    max_assist = df["assists_per_game"].max()
    condition_max = max_assist == 6.7
    rows = df[df["assists_per_game"] == max_assist]
    condition_player = ((rows["age"] == 21) & (rows["position"] == "forward")).any()
    truth = condition_max and condition_player
    if truth:
        expl = f"Max assists = {max_assist} by a 21‑year‑old forward."
    else:
        parts = []
        if not condition_max:
            parts.append(f"Max assists is {max_assist}, not 6.7.")
        if not condition_player:
            parts.append("No 21‑year‑old forward has the max assists.")
        expl = " ".join(parts)
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Two players logged the maximum minutes per game of 35.6 minutes."""
    max_min = df["minutes_per_game"].max()
    count = (df["minutes_per_game"] == max_min).sum()
    truth = (max_min == 35.6) and (count == 2)
    if truth:
        expl = f"Maximum minutes = {max_min} logged by exactly 2 players."
    else:
        expl = f"Maximum minutes = {max_min} (expected 35.6) logged by {count} players."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The maximum games played (77) is achieved by a guard and a forward."""
    max_games = df["games_played"].max()
    rows = df[df["games_played"] == max_games]
    has_guard = (rows["position"] == "guard").any()
    has_forward = (rows["position"] == "forward").any()
    truth = (max_games == 77) and has_guard and has_forward
    if truth:
        expl = f"Max games = {max_games} achieved by guard(s) and forward(s)."
    else:
        parts = []
        if max_games != 77:
            parts.append(f"Max games = {max_games}, not 77.")
        if not has_guard:
            parts.append("No guard with max games.")
        if not has_forward:
            parts.append("No forward with max games.")
        expl = " ".join(parts)
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All players older than 30 are forwards."""
    older = df[df["age"] > 30]
    condition = older["position"] == "forward"
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >30 are forwards."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} players >30 are not forwards (positions: {viol['position'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All centers are aged between 20 and 28 inclusive."""
    centers = df[df["position"] == "center"]
    condition = centers["age"].between(20, 28, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers are aged 20‑28."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate age range (ages: {viol['age'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No guard averages more than 11 rebounds per game."""
    guards = df[df["position"] == "guard"]
    condition = guards["rebounds_per_game"] <= 11
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have ≤11 rebounds."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards exceed 11 rebounds (values: {viol['rebounds_per_game'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. At least one forward has rebounds per game above 11 (11.6)."""
    forwards = df[df["position"] == "forward"]
    condition = forwards["rebounds_per_game"] > 11
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} forward(s) have >11 rebounds."
    else:
        expl = "No forward exceeds 11 rebounds."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All players with minutes per game above 35 have points per game of at least 13.5."""
    subset = df[df["minutes_per_game"] > 35]
    condition = subset["points_per_game"] >= 13.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >35 min have ≥13.5 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players >35 min have <13.5 PPG (PPG: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The maximum rebounds per game (11.6) is recorded by a 21-year-old forward."""
    max_reb = df["rebounds_per_game"].max()
    condition_max = max_reb == 11.6
    rows = df[df["rebounds_per_game"] == max_reb]
    condition_player = ((rows["age"] == 21) & (rows["position"] == "forward")).any()
    truth = condition_max and condition_player
    if truth:
        expl = f"Max rebounds = {max_reb} by a 21‑year‑old forward."
    else:
        parts = []
        if not condition_max:
            parts.append(f"Max rebounds = {max_reb}, not 11.6.")
        if not condition_player:
            parts.append("No 21‑year‑old forward has the max rebounds.")
        expl = " ".join(parts)
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Centers have the highest average minutes per game (≈31.7) among positions."""
    avg_minutes = df.groupby("position")["minutes_per_game"].mean()
    max_pos = avg_minutes.idxmax()
    truth = max_pos == "center"
    if truth:
        expl = f"Center avg minutes = {avg_minutes['center']:.2f} (highest)."
    else:
        expl = f"Center avg minutes = {avg_minutes.get('center', 'N/A')}, highest is {max_pos} with {avg_minutes[max_pos]:.2f}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Guards have the highest average assists per game (≈5.8) among positions."""
    avg_assist = df.groupby("position")["assists_per_game"].mean()
    max_pos = avg_assist.idxmax()
    truth = max_pos == "guard"
    if truth:
        expl = f"Guard avg assists = {avg_assist['guard']:.2f} (highest)."
    else:
        expl = f"Guard avg assists = {avg_assist.get('guard', 'N/A')}, highest is {max_pos} with {avg_assist[max_pos]:.2f}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All players with rebounds per game above 10 are forwards."""
    subset = df[df["rebounds_per_game"] > 10]
    condition = subset["position"] == "forward"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >10 rebounds are forwards."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players >10 rebounds are not forwards (positions: {viol['position'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All players with assists per game above 6 are forwards or guards."""
    subset = df[df["assists_per_game"] > 6]
    condition = subset["position"].isin(["forward", "guard"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >6 assists are forwards or guards."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players >6 assists have other positions (positions: {viol['position'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. At least one center averages more than 20 points per game."""
    centers = df[df["position"] == "center"]
    truth = (centers["points_per_game"] > 20).any()
    if truth:
        expl = f"At least one center exceeds 20 PPG."
    else:
        expl = "No center exceeds 20 PPG."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players who played exactly 77 games have points per game above 20."""
    subset = df[df["games_played"] == 77]
    condition = subset["points_per_game"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players with 77 games have >20 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players with 77 games have ≤20 PPG (PPG: {viol['points_per_game'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most players (12 of 15) have points per game above 14."""
    total = len(df)
    count_above = (df["points_per_game"] > 14).sum()
    truth = (total == 15) and (count_above == 12)
    if truth:
        expl = f"Exactly 12 of 15 players have >14 PPG."
    else:
        expl = f"Dataset has {total} players, {count_above} have >14 PPG (expected 12 of 15)."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All players younger than 25 have minutes per game at least 24.3."""
    subset = df[df["age"] < 25]
    condition = subset["minutes_per_game"] >= 24.3
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players <25 have ≥24.3 minutes."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players <25 have <24.3 minutes (minutes: {viol['minutes_per_game'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Centers have a slightly higher average points per game (≈17.7) than guards (≈17.5)."""
    avg_points = df.groupby("position")["points_per_game"].mean()
    center_avg = avg_points.get("center")
    guard_avg = avg_points.get("guard")
    truth = (center_avg is not None) and (guard_avg is not None) and (center_avg > guard_avg)
    if truth:
        expl = f"Center avg PPG = {center_avg:.2f} > Guard avg PPG = {guard_avg:.2f}."
    else:
        expl = f"Center avg PPG = {center_avg}, Guard avg PPG = {guard_avg} (center not higher)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The youngest players (age 20) include a forward who scores 24.8 points per game."""
    youngest = df[df["age"] == 20]
    condition = ((youngest["position"] == "forward") & (youngest["points_per_game"] == 24.8)).any()
    truth = condition
    if truth:
        expl = "A 20‑year‑old forward with 24.8 PPG exists."
    else:
        expl = "No 20‑year‑old forward with exactly 24.8 PPG found."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_6.csv")
    # Convert columns to numeric where possible
    for col in ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]:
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
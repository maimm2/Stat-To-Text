import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All bus routes have a distance greater than 60 km."""
    condition = df["distance_km"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have distance > 60 km."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All bus routes have an average speed of at least 46.5 kph."""
    condition = df["avg_speed_kph"] >= 46.5
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have avg speed >= 46.5 kph."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All bus routes have a delay of no more than 28 minutes."""
    condition = df["delay_minutes"] <= 28
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have delay <= 28 minutes."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All bus routes have fuel consumption no more than 48.2 liters."""
    condition = df["fuel_used_l"] <= 48.2
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have fuel <= 48.2 liters."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate the rule (fuel: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All bus routes have a distance no greater than 217.7 km."""
    condition = df["distance_km"] <= 217.7
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have distance <= 217.7 km."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All routes with an average speed above 55 kph have a delay of less than 30 minutes."""
    subset = df[df["avg_speed_kph"] > 55]
    if subset.empty:
        return True, "No routes with avg speed > 55 kph to evaluate."
    condition = subset["delay_minutes"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} routes with avg speed > 55 kph have delay < 30 minutes."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with a distance greater than 200 km have an average speed below 55 kph."""
    subset = df[df["distance_km"] > 200]
    if subset.empty:
        return True, "No routes with distance > 200 km to evaluate."
    condition = subset["avg_speed_kph"] < 55
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} routes with distance > 200 km have avg speed < 55 kph."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All routes with weather 'cloudy' have a delay of at least 12 minutes."""
    subset = df[df["weather"] == "cloudy"]
    if subset.empty:
        return True, "No cloudy routes to evaluate."
    condition = subset["delay_minutes"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cloudy routes have delay >= 12 minutes."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cloudy routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All routes with weather 'cloudy' have a delay of no more than 28 minutes."""
    subset = df[df["weather"] == "cloudy"]
    if subset.empty:
        return True, "No cloudy routes to evaluate."
    condition = subset["delay_minutes"] <= 28
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cloudy routes have delay <= 28 minutes."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cloudy routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All routes with weather 'cloudy' have fuel consumption no more than 48.2 liters."""
    subset = df[df["weather"] == "cloudy"]
    if subset.empty:
        return True, "No cloudy routes to evaluate."
    condition = subset["fuel_used_l"] <= 48.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cloudy routes have fuel <= 48.2 liters."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cloudy routes violate the rule (fuel: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All routes with weather 'cloudy' have a distance no greater than 217.7 km."""
    subset = df[df["weather"] == "cloudy"]
    if subset.empty:
        return True, "No cloudy routes to evaluate."
    condition = subset["distance_km"] <= 217.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} cloudy routes have distance <= 217.7 km."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} cloudy routes violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most bus routes have a delay of at least 20 minutes."""
    total = len(df)
    count = df[df["delay_minutes"] >= 20].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have delay >= 20 minutes."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have delay >= 20 minutes."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most bus routes have a fuel consumption less than 30 liters."""
    total = len(df)
    count = df[df["fuel_used_l"] < 30].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have fuel < 30 liters."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have fuel < 30 liters."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most bus routes have an average speed above 50 kph."""
    total = len(df)
    count = df[df["avg_speed_kph"] > 50].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have avg speed > 50 kph."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have avg speed > 50 kph."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most bus routes have a distance less than 150 km."""
    total = len(df)
    count = df[df["distance_km"] < 150].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have distance < 150 km."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of routes have distance < 150 km."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most routes with weather 'cloudy' have a delay of at least 20 minutes."""
    subset = df[df["weather"] == "cloudy"]
    total = len(subset)
    if total == 0:
        return True, "No cloudy routes to evaluate."
    count = subset[subset["delay_minutes"] >= 20].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have delay >= 20 minutes."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have delay >= 20 minutes."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most routes with weather 'cloudy' have a fuel consumption less than 30 liters."""
    subset = df[df["weather"] == "cloudy"]
    total = len(subset)
    if total == 0:
        return True, "No cloudy routes to evaluate."
    count = subset[subset["fuel_used_l"] < 30].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have fuel < 30 liters."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have fuel < 30 liters."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most routes with weather 'cloudy' have a delay of less than 30 minutes."""
    subset = df[df["weather"] == "cloudy"]
    total = len(subset)
    if total == 0:
        return True, "No cloudy routes to evaluate."
    count = subset[subset["delay_minutes"] < 30].shape[0]
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have delay < 30 minutes."
    else:
        expl = f"{proportion*100:.1f}% ({count}/{total}) of cloudy routes have delay < 30 minutes."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one bus route with a delay of exactly 3 minutes."""
    exists = (df["delay_minutes"] == 3).any()
    if exists:
        count = df[df["delay_minutes"] == 3].shape[0]
        expl = f"Found {count} route(s) with delay exactly 3 minutes."
    else:
        expl = "No route has delay exactly 3 minutes."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one bus route with a delay of exactly 12 minutes."""
    exists = (df["delay_minutes"] == 12).any()
    if exists:
        count = df[df["delay_minutes"] == 12].shape[0]
        expl = f"Found {count} route(s) with delay exactly 12 minutes."
    else:
        expl = "No route has delay exactly 12 minutes."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_43.csv")

    # Convert numeric columns
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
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
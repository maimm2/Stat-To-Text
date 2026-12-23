import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All bus routes have a delay of at most 27 minutes."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["delay_minutes"] <= 27
    truth = condition.all()
    if truth:
        expl = f"All {len(bus)} bus routes have delay <= 27 minutes."
    else:
        viol = bus[~condition]
        expl = f"{len(viol)} bus routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one truck route with an average speed greater than 60 kph."""
    truck = df[df["vehicle_type"] == "truck"]
    condition = truck["avg_speed_kph"] > 60
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} truck route(s) have avg_speed > 60 kph."
    else:
        expl = "No truck route has avg_speed > 60 kph."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most routes have a distance greater than 100 km."""
    total = len(df)
    count = (df["distance_km"] > 100).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} routes (>{total/2}) have distance > 100 km."
    else:
        expl = f"Only {count} out of {total} routes have distance > 100 km."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No route has a fuel usage less than 9 liters."""
    condition = df["fuel_used_l"] >= 9
    truth = condition.all()
    if truth:
        expl = "All routes have fuel usage >= 9 liters."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} route(s) have fuel usage < 9 liters (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a route is a van, then its average speed is at least 48.7 kph."""
    van = df[df["vehicle_type"] == "van"]
    condition = van["avg_speed_kph"] >= 48.7
    truth = condition.all()
    if truth:
        expl = f"All {len(van)} van routes have avg_speed >= 48.7 kph."
    else:
        viol = van[~condition]
        expl = f"{len(viol)} van route(s) violate the rule (avg_speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All routes with weather 'rain' have a delay of at least 8 minutes."""
    rain = df[df["weather"] == "rain"]
    condition = rain["delay_minutes"] >= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rainy routes have delay >= 8 minutes."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rainy route(s) violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one route with a delay of exactly 27 minutes."""
    condition = df["delay_minutes"] == 27
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} route(s) have delay exactly 27 minutes."
    else:
        expl = "No route has delay exactly 27 minutes."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All routes with distance over 200 km have an average speed over 50 kph."""
    over200 = df[df["distance_km"] > 200]
    condition = over200["avg_speed_kph"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(over200)} routes with distance > 200 km have avg_speed > 50 kph."
    else:
        viol = over200[~condition]
        expl = f"{len(viol)} route(s) with distance > 200 km violate the rule (avg_speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No bus route has a fuel usage greater than 48 liters."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["fuel_used_l"] <= 48
    truth = condition.all()
    if truth:
        expl = f"All {len(bus)} bus routes have fuel usage <= 48 liters."
    else:
        viol = bus[~condition]
        expl = f"{len(viol)} bus route(s) violate the rule (fuel_usages: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a route has weather 'cloudy', then its delay is at most 27 minutes."""
    cloudy = df[df["weather"] == "cloudy"]
    condition = cloudy["delay_minutes"] <= 27
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy routes have delay <= 27 minutes."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} cloudy route(s) violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one truck route with a delay less than 7 minutes."""
    truck = df[df["vehicle_type"] == "truck"]
    condition = truck["delay_minutes"] < 7
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} truck route(s) have delay < 7 minutes."
    else:
        expl = "No truck route has delay < 7 minutes."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with average speed over 60 kph have a delay less than 10 minutes."""
    over60 = df[df["avg_speed_kph"] > 60]
    condition = over60["delay_minutes"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(over60)} routes with avg_speed > 60 kph have delay < 10 minutes."
    else:
        viol = over60[~condition]
        expl = f"{len(viol)} route(s) with avg_speed > 60 kph violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No route has a delay greater than 27 minutes."""
    condition = df["delay_minutes"] <= 27
    truth = condition.all()
    if truth:
        expl = "All routes have delay <= 27 minutes."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} route(s) have delay > 27 minutes (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All truck routes have a fuel usage less than 40 liters."""
    truck = df[df["vehicle_type"] == "truck"]
    condition = truck["fuel_used_l"] < 40
    truth = condition.all()
    if truth:
        expl = f"All {len(truck)} truck routes have fuel usage < 40 liters."
    else:
        viol = truck[~condition]
        expl = f"{len(viol)} truck route(s) violate the rule (fuel_usages: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one bus route with a delay of exactly 3 minutes."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["delay_minutes"] == 3
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} bus route(s) have delay exactly 3 minutes."
    else:
        expl = "No bus route has delay exactly 3 minutes."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All routes with distance less than 110 km have a delay greater than 5 minutes."""
    under110 = df[df["distance_km"] < 110]
    condition = under110["delay_minutes"] > 5
    truth = condition.all()
    if truth:
        expl = f"All {len(under110)} routes with distance < 110 km have delay > 5 minutes."
    else:
        viol = under110[~condition]
        expl = f"{len(viol)} route(s) with distance < 110 km violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a route is a bus and its distance is over 200 km, then its delay is less than 10 minutes."""
    bus_over200 = df[(df["vehicle_type"] == "bus") & (df["distance_km"] > 200)]
    condition = bus_over200["delay_minutes"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(bus_over200)} bus routes with distance > 200 km have delay < 10 minutes."
    else:
        viol = bus_over200[~condition]
        expl = f"{len(viol)} bus route(s) with distance > 200 km violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one route with weather 'windy' and delay over 10 minutes."""
    windy = df[(df["weather"] == "windy") & (df["delay_minutes"] > 10)]
    truth = not windy.empty
    if truth:
        count = len(windy)
        expl = f"{count} route(s) have weather 'windy' and delay > 10 minutes."
    else:
        expl = "No route has weather 'windy' with delay > 10 minutes."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All routes with average speed below 50 kph have a delay less than 30 minutes."""
    below50 = df[df["avg_speed_kph"] < 50]
    condition = below50["delay_minutes"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(below50)} routes with avg_speed < 50 kph have delay < 30 minutes."
    else:
        viol = below50[~condition]
        expl = f"{len(viol)} route(s) with avg_speed < 50 kph violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No van route has a delay greater than 25 minutes."""
    van = df[df["vehicle_type"] == "van"]
    condition = van["delay_minutes"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(van)} van routes have delay <= 25 minutes."
    else:
        viol = van[~condition]
        expl = f"{len(viol)} van route(s) violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_13.csv")

    # Convert numeric columns
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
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
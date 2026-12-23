import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks have average speed less than or equal to 59.1 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] <= 59.1
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks satisfy avg_speed <= 59.1 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All trucks have distance greater than 220 km."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["distance_km"] > 220
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have distance > 220 km."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All vans have average speed greater than or equal to 49.1 kph."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["avg_speed_kph"] >= 49.1
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans satisfy avg_speed >= 49.1 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All vans have fuel consumption less than or equal to 39.0 liters."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["fuel_used_l"] <= 39.0
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans satisfy fuel_used <= 39.0 liters."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All buses have average speed less than or equal to 65.6 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["avg_speed_kph"] <= 65.6
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses satisfy avg_speed <= 65.6 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All buses have fuel consumption less than or equal to 50.8 liters."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["fuel_used_l"] <= 50.8
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses satisfy fuel_used <= 50.8 liters."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with weather rainy have delay less than or equal to 22 minutes."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["delay_minutes"] <= 22
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy routes have delay <= 22 minutes."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy routes violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All routes with weather windy have delay less than or equal to 25 minutes."""
    windy = df[df["weather"] == "windy"]
    condition = windy["delay_minutes"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes have delay <= 25 minutes."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate the rule."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All routes with weather clear have delay less than or equal to 29 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 29
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes have delay <= 29 minutes."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate the rule."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All routes with weather cloudy have delay less than or equal to 29 minutes."""
    cloudy = df[df["weather"] == "cloudy"]
    condition = cloudy["delay_minutes"] <= 29
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy routes have delay <= 29 minutes."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} cloudy routes violate the rule."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All routes with distance greater than 200 km have fuel consumption less than or equal to 50.8 liters."""
    long = df[df["distance_km"] > 200]
    condition = long["fuel_used_l"] <= 50.8
    truth = condition.all()
    if truth:
        expl = f"All {len(long)} routes >200 km have fuel_used <= 50.8 liters."
    else:
        viol = long[~condition]
        expl = f"{len(viol)} routes >200 km violate the rule."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with distance greater than 200 km have average speed less than or equal to 65.6 kph."""
    long = df[df["distance_km"] > 200]
    condition = long["avg_speed_kph"] <= 65.6
    truth = condition.all()
    if truth:
        expl = f"All {len(long)} routes >200 km have avg_speed <= 65.6 kph."
    else:
        viol = long[~condition]
        expl = f"{len(viol)} routes >200 km violate the rule."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All routes with vehicle type van have distance greater than 90 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} van routes have distance > 90 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} van routes violate the rule."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All routes with vehicle type bus have distance greater than 80 km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["distance_km"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} bus routes have distance > 80 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} bus routes violate the rule."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All routes with vehicle type truck have fuel consumption greater than or equal to 25.9 liters."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] >= 25.9
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} truck routes have fuel_used >= 25.9 liters."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} truck routes violate the rule."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one route with weather rainy and delay greater than 20 minutes."""
    rainy = df[(df["weather"] == "rainy") & (df["delay_minutes"] > 20)]
    truth = not rainy.empty
    if truth:
        expl = f"Found {len(rainy)} rainy routes with delay > 20 minutes."
    else:
        expl = "No rainy route has delay > 20 minutes."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No route has delay greater than 30 minutes."""
    max_delay = df["delay_minutes"].max()
    truth = max_delay <= 30
    if truth:
        expl = f"Maximum delay is {max_delay} minutes, which is <= 30."
    else:
        viol = df[df["delay_minutes"] > 30]
        expl = f"{len(viol)} routes have delay > 30 minutes."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most routes have fuel consumption less than or equal to 50 liters."""
    total = len(df)
    count_le_50 = (df["fuel_used_l"] <= 50).sum()
    proportion = count_le_50 / total
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of routes have fuel_used <= 50 liters."
    else:
        expl = f"Only {proportion*100:.1f}% of routes have fuel_used <= 50 liters."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All routes with weather windy have average speed greater than or equal to 47.8 kph."""
    windy = df[df["weather"] == "windy"]
    condition = windy["avg_speed_kph"] >= 47.8
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes have avg_speed >= 47.8 kph."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate the rule."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All routes with vehicle type van have delay less than or equal to 29 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["delay_minutes"] <= 29
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} van routes have delay <= 29 minutes."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} van routes violate the rule."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_83.csv")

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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All bus routes have average speed between 46.5 and 62.3 kph."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["avg_speed_kph"].between(46.5, 62.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(bus)} bus routes satisfy the speed range."
    else:
        viol = bus[~condition]
        expl = f"{len(viol)} bus routes violate the range (speeds: {viol['avg_speed_kph'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All routes have average speed greater than 45 kph."""
    condition = df["avg_speed_kph"] > 45
    truth = condition.all()
    if truth:
        expl = "Every route exceeds 45 kph."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes do not (speeds: {viol['avg_speed_kph'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All bus routes have fuel used less than 50 liters."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["fuel_used_l"] < 50
    truth = condition.all()
    if truth:
        expl = f"All {len(bus)} bus routes use <50 L fuel."
    else:
        viol = bus[~condition]
        expl = f"{len(viol)} bus routes violate (fuel used: {viol['fuel_used_l'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All routes with vehicle type bus have distance greater than 60 km."""
    bus = df[df["vehicle_type"] == "bus"]
    condition = bus["distance_km"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(bus)} bus routes have distance >60 km."
    else:
        viol = bus[~condition]
        expl = f"{len(viol)} bus routes violate (distances: {viol['distance_km'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All routes with weather clear have delay of at least 12 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have delay >=12."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear-weather routes violate (delays: {viol['delay_minutes'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No truck route has fuel used above 31 liters."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] <= 31
    truth = condition.all()
    if truth:
        expl = f"No truck route exceeds 31 L fuel."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} truck routes exceed (fuel used: {viol['fuel_used_l'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No bus route has weather rain and delay less than 20 minutes."""
    bus_rain = df[(df["vehicle_type"] == "bus") & (df["weather"] == "rain")]
    condition = bus_rain["delay_minutes"] >= 20
    truth = condition.all()
    if truth:
        expl = f"No bus route with rain has delay <20."
    else:
        viol = bus_rain[~condition]
        expl = f"{len(viol)} bus routes violate (delays: {viol['delay_minutes'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No van route has weather rainy."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["weather"] != "rainy"
    truth = condition.all()
    if truth:
        expl = f"No van route reports weather 'rainy'."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} van routes have weather 'rainy' (ids: {viol['route_id'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If the weather is windy, then the delay is at most 25 minutes."""
    windy = df[df["weather"] == "windy"]
    condition = windy["delay_minutes"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes have delay <=25."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate (delays: {viol['delay_minutes'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If vehicle type is van, then distance is at least 93.1 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] >= 93.1
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans travel >=93.1 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (distances: {viol['distance_km'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If vehicle type is truck, then average speed is at least 50 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] >= 50
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have speed >=50 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (speeds: {viol['avg_speed_kph'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If distance is less than 80 km, then average speed is above 60 kph."""
    short = df[df["distance_km"] < 80]
    condition = short["avg_speed_kph"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(short)} short routes have speed >60 kph."
    else:
        viol = short[~condition]
        expl = f"{len(viol)} short routes violate (speeds: {viol['avg_speed_kph'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If weather is clear, then delay is at least 12 minutes."""
    # Same logic as stmt_5
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] >= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have delay >=12."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear-weather routes violate (delays: {viol['delay_minutes'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If average speed is above 60 kph, then vehicle type is bus."""
    fast = df[df["avg_speed_kph"] > 60]
    condition = fast["vehicle_type"] == "bus"
    truth = condition.all()
    if truth:
        expl = f"All {len(fast)} fast routes are buses."
    else:
        viol = fast[~condition]
        expl = f"{len(viol)} fast routes are not buses (types: {viol['vehicle_type'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one bus route with distance over 210 km."""
    exists = ((df["vehicle_type"] == "bus") & (df["distance_km"] > 210)).any()
    if exists:
        expl = "At least one bus route exceeds 210 km."
    else:
        expl = "No bus route exceeds 210 km."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one route with weather cloudy and delay of exactly 28 minutes."""
    exists = ((df["weather"] == "cloudy") & (df["delay_minutes"] == 28)).any()
    if exists:
        expl = "Found a cloudy route with 28‑minute delay."
    else:
        expl = "No cloudy route with exactly 28‑minute delay."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one route where fuel used equals 48.0 liters."""
    exists = (df["fuel_used_l"] == 48.0).any()
    if exists:
        expl = "At least one route uses exactly 48.0 L fuel."
    else:
        expl = "No route uses exactly 48.0 L fuel."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one route with average speed exactly 46.8 kph."""
    exists = (df["avg_speed_kph"] == 46.8).any()
    if exists:
        expl = "At least one route has avg speed 46.8 kph."
    else:
        expl = "No route has avg speed 46.8 kph."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one route with distance exactly 124.7 km."""
    exists = (df["distance_km"] == 124.7).any()
    if exists:
        expl = "At least one route has distance 124.7 km."
    else:
        expl = "No route has distance 124.7 km."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. Most routes have delay of 24 minutes or more."""
    total = len(df)
    count = (df["delay_minutes"] >= 24).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count}/{total} routes ({count/total:.1%}) have delay >=24."
    else:
        expl = f"Only {count}/{total} routes ({count/total:.1%}) have delay >=24."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_43.csv")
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
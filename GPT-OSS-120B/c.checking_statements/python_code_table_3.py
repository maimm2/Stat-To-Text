import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks have delay_minutes less than 20."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["delay_minutes"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have delay < 20 minutes."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All clear-weather routes have average speed at least 51.5 kph."""
    clear = df[df["weather"] == "clear"]
    condition = clear["avg_speed_kph"] >= 51.5
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have avg speed >= 51.5 kph."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All vans used less than 48 liters of fuel."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["fuel_used_l"] < 48
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans used < 48 L fuel."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All buses traveled more than 100 km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["distance_km"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses traveled > 100 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All routes have average speed between 50 and 65 kph."""
    condition = df["avg_speed_kph"].between(50, 65, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} routes have avg speed in [50,65] kph."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No van has average speed below 50 kph."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["avg_speed_kph"] >= 50
    truth = condition.all()
    if truth:
        expl = f"No van has avg speed < 50 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one truck with average speed over 60 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] > 60
    truth = condition.any()
    if truth:
        viol = trucks[condition]
        expl = f"Found {len(viol)} truck(s) with avg speed > 60 kph."
    else:
        expl = "No truck exceeds 60 kph avg speed."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one van with distance less than 90 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] < 90
    truth = condition.any()
    if truth:
        viol = vans[condition]
        expl = f"Found {len(viol)} van(s) with distance < 90 km."
    else:
        expl = "No van has distance < 90 km."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one bus with delay less than 6 minutes."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["delay_minutes"] < 6
    truth = condition.any()
    if truth:
        viol = buses[condition]
        expl = f"Found {len(viol)} bus(es) with delay < 6 min."
    else:
        expl = "No bus has delay < 6 min."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one route with fuel used greater than 45 liters."""
    condition = df["fuel_used_l"] > 45
    truth = condition.any()
    if truth:
        viol = df[condition]
        expl = f"Found {len(viol)} route(s) with fuel > 45 L."
    else:
        expl = "No route uses > 45 L fuel."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one bus that experienced windy weather."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["weather"] == "windy"
    truth = condition.any()
    if truth:
        viol = buses[condition]
        expl = f"Found {len(viol)} bus(es) with windy weather."
    else:
        expl = "No bus experienced windy weather."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a vehicle is a bus, then its distance is greater than 110 km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["distance_km"] > 110
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have distance > 110 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If delay_minutes exceeds 20, then the weather is either clear or windy."""
    delayed = df[df["delay_minutes"] > 20]
    condition = delayed["weather"].isin(["clear", "windy"])
    truth = condition.all()
    if truth:
        expl = f"All {len(delayed)} delayed rows have weather clear or windy."
    else:
        viol = delayed[~condition]
        expl = f"{len(viol)} rows violate (weather: {', '.join(viol['weather'].tolist())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If the vehicle is a truck, then fuel used is less than 36 liters."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] < 36
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks use < 36 L fuel."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If the weather is cloudy, then delay_minutes is less than 20."""
    cloudy = df[df["weather"] == "cloudy"]
    condition = cloudy["delay_minutes"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy rows have delay < 20."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} rows violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a van travels in rain, then its distance is greater than 100 km."""
    vans_rain = df[(df["vehicle_type"] == "van") & (df["weather"] == "rain")]
    condition = vans_rain["distance_km"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(vans_rain)} vans in rain have distance > 100 km."
    else:
        viol = vans_rain[~condition]
        expl = f"{len(viol)} vans violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vans used less than 20 liters of fuel."""
    vans = df[df["vehicle_type"] == "van"]
    count_total = len(vans)
    count_less = (vans["fuel_used_l"] < 20).sum()
    truth = count_less > count_total / 2
    if truth:
        expl = f"{count_less}/{count_total} vans ({count_less/count_total:.1%}) used < 20 L."
    else:
        expl = f"Only {count_less}/{count_total} vans ({count_less/count_total:.1%}) used < 20 L."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The longest distance recorded is 228.0 km, achieved by a van."""
    max_dist = df["distance_km"].max()
    rows_max = df[df["distance_km"] == max_dist]
    condition = (abs(max_dist - 228.0) < 1e-6) and (rows_max["vehicle_type"] == "van").all()
    truth = condition
    if truth:
        expl = f"Longest distance is 228.0 km and all such rows are vans ({len(rows_max)} record(s))."
    else:
        expl = f"Longest distance is {max_dist} km; condition fails (vehicle types: {', '.join(rows_max['vehicle_type'].unique())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The shortest distance recorded is 65.6 km, achieved by a truck."""
    min_dist = df["distance_km"].min()
    rows_min = df[df["distance_km"] == min_dist]
    condition = (abs(min_dist - 65.6) < 1e-6) and (rows_min["vehicle_type"] == "truck").all()
    truth = condition
    if truth:
        expl = f"Shortest distance is 65.6 km and all such rows are trucks ({len(rows_min)} record(s))."
    else:
        expl = f"Shortest distance is {min_dist} km; condition fails (vehicle types: {', '.join(rows_min['vehicle_type'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The truck route R003011 has the highest fuel consumption per kilometer of any route."""
    df = df.copy()
    df["fuel_per_km"] = df["fuel_used_l"] / df["distance_km"]
    max_fpk = df["fuel_per_km"].max()
    target_row = df[(df["route_id"] == "R003011") & (df["vehicle_type"] == "truck")]
    if target_row.empty:
        truth = False
        expl = "Route R003011 with vehicle_type truck not found."
    else:
        target_fpk = target_row["fuel_per_km"].iloc[0]
        truth = abs(target_fpk - max_fpk) < 1e-9
        if truth:
            expl = f"Route R003011 fuel per km = {target_fpk:.4f}, which is the maximum."
        else:
            expl = f"Route R003011 fuel per km = {target_fpk:.4f}, but max is {max_fpk:.4f}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_3.csv")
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
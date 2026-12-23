import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks have a distance greater than 70 km."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["distance_km"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have distance > 70 km."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All vans have an average speed of at least 50.6 kph."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["avg_speed_kph"] >= 50.6
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have avg speed ≥ 50.6 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All bus routes use less than 50 liters of fuel."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["fuel_used_l"] < 50
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} bus routes use < 50 L fuel."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} bus routes violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All routes with clear weather have an average speed above 45 kph."""
    clear = df[df["weather"] == "clear"]
    condition = clear["avg_speed_kph"] > 45
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have avg speed > 45 kph."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear-weather routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one van with fuel consumption over 45 liters."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["fuel_used_l"] > 45
    truth = condition.any()
    if truth:
        viol = vans[condition]
        expl = f"Found {len(viol)} van(s) with fuel > 45 L (e.g., {viol.iloc[0]['fuel_used_l']})."
    else:
        expl = "No van has fuel consumption > 45 L."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one truck with a delay of less than 10 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["delay_minutes"] < 10
    truth = condition.any()
    if truth:
        viol = trucks[condition]
        expl = f"Found {len(viol)} truck(s) with delay < 10 min (e.g., {viol.iloc[0]['delay_minutes']} min)."
    else:
        expl = "No truck has delay < 10 minutes."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one bus with an average speed below 50 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["avg_speed_kph"] < 50
    truth = condition.any()
    if truth:
        viol = buses[condition]
        expl = f"Found {len(viol)} bus(es) with avg speed < 50 kph (e.g., {viol.iloc[0]['avg_speed_kph']} kph)."
    else:
        expl = "No bus has avg speed < 50 kph."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one route with a distance exceeding 200 km."""
    condition = df["distance_km"] > 200
    truth = condition.any()
    if truth:
        viol = df[condition]
        expl = f"Found {len(viol)} route(s) with distance > 200 km (e.g., {viol.iloc[0]['distance_km']} km)."
    else:
        expl = "No route exceeds 200 km."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one route with a delay of exactly 3 minutes."""
    condition = df["delay_minutes"] == 3
    truth = condition.any()
    if truth:
        viol = df[condition]
        expl = f"Found {len(viol)} route(s) with delay = 3 min (route_id(s): {', '.join(map(str, viol['route_id'].tolist()))})."
    else:
        expl = "No route has delay exactly 3 minutes."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. More routes are recorded under windy weather than under rainy weather."""
    windy = len(df[df["weather"] == "windy"])
    rainy = len(df[df["weather"] == "rainy"])
    truth = windy > rainy
    expl = f"Windy routes: {windy}, Rainy routes: {rainy}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The majority of vans have a delay greater than 15 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    total = len(vans)
    if total == 0:
        return False, "No van records to evaluate."
    condition = vans["delay_minutes"] > 15
    count = condition.sum()
    truth = count > total / 2
    expl = f"{count} out of {total} vans have delay > 15 min."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No truck has an average speed below 45 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] >= 45
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have avg speed ≥ 45 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No bus has a distance less than 70 km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["distance_km"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have distance ≥ 70 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If the weather is rainy, then the average speed is below 62 kph."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["avg_speed_kph"] < 62
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy routes have avg speed < 62 kph."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If the vehicle type is van, then fuel used is at most 49 liters."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["fuel_used_l"] <= 49
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans use ≤ 49 L fuel."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If the average speed exceeds 60 kph, then the vehicle is a van or a truck."""
    fast = df[df["avg_speed_kph"] > 60]
    condition = fast["vehicle_type"].isin(["van", "truck"])
    truth = condition.all()
    if truth:
        expl = f"All {len(fast)} fast routes belong to van or truck."
    else:
        viol = fast[~condition]
        expl = f"{len(viol)} fast routes violate (vehicle types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If the distance is greater than 200 km, then the vehicle type is a van or a truck."""
    long_dist = df[df["distance_km"] > 200]
    condition = long_dist["vehicle_type"].isin(["van", "truck"])
    truth = condition.all()
    if truth:
        expl = f"All {len(long_dist)} routes >200 km are van or truck."
    else:
        viol = long_dist[~condition]
        expl = f"{len(viol)} long routes violate (vehicle types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If the weather is clear, then fuel used is at least 18.7 liters."""
    clear = df[df["weather"] == "clear"]
    condition = clear["fuel_used_l"] >= 18.7
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes use ≥ 18.7 L fuel."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If the vehicle type is bus, then the delay is at least 20 minutes."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["delay_minutes"] >= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have delay ≥ 20 min."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All routes with windy weather have a delay of at least 3 minutes."""
    windy = df[df["weather"] == "windy"]
    condition = windy["delay_minutes"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes have delay ≥ 3 min."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_63.csv")
    # Convert numeric columns safely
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
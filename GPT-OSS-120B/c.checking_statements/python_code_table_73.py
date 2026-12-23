import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks have an average speed of at least 45.6 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] >= 45.6
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks meet the speed requirement."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All buses have a delay of 26 minutes or less."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["delay_minutes"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have delay ≤26."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All routes recorded under windy weather used at least 10.3 liters of fuel."""
    windy = df[df["weather"] == "windy"]
    condition = windy["fuel_used_l"] >= 10.3
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes used ≥10.3 L."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No route with clear weather experienced a delay greater than 15 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 15
    truth = condition.all()
    if truth:
        expl = f"No clear-weather route exceeds 15 min delay."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes exceed 15 min (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most routes (9 out of 15) have an average speed exceeding 50 kph."""
    total = len(df)
    count = (df["avg_speed_kph"] > 50).sum()
    truth = (total == 15) and (count >= 9)
    expl = f"{count} out of {total} routes exceed 50 kph."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most vans (7 out of 8) have a delay greater than 10 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    total = len(vans)
    count = (vans["delay_minutes"] > 10).sum()
    truth = (total == 8) and (count >= 7)
    expl = f"{count} out of {total} vans have delay >10 min."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one van that used less than 20 liters of fuel."""
    vans = df[df["vehicle_type"] == "van"]
    truth = (vans["fuel_used_l"] < 20).any()
    if truth:
        viol = vans[vans["fuel_used_l"] < 20].iloc[0]
        expl = f"Van {viol['route_id']} used {viol['fuel_used_l']} L (<20)."
    else:
        expl = "No van used less than 20 L."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one truck with a delay of more than 15 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    truth = (trucks["delay_minutes"] > 15).any()
    if truth:
        viol = trucks[trucks["delay_minutes"] > 15].iloc[0]
        expl = f"Truck {viol['route_id']} has delay {viol['delay_minutes']} min (>15)."
    else:
        expl = "No truck has delay >15 min."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If the vehicle type is truck, then the distance traveled does not exceed 121.5 km."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["distance_km"] <= 121.5
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks travel ≤121.5 km."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a route is recorded as cloudy and the vehicle is a van, then the delay is at least 16 minutes."""
    subset = df[(df["weather"] == "cloudy") & (df["vehicle_type"] == "van")]
    if subset.empty:
        truth = True
        expl = "No cloudy van routes; condition vacuously true."
    else:
        condition = subset["delay_minutes"] >= 16
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} cloudy van routes have delay ≥16 min."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If the weather is rainy, the average speed is at most 60.5 kph."""
    rainy = df[df["weather"] == "rain"]
    if rainy.empty:
        truth = True
        expl = "No rainy routes; condition vacuously true."
    else:
        condition = rainy["avg_speed_kph"] <= 60.5
        truth = condition.all()
        if truth:
            expl = f"All {len(rainy)} rainy routes meet speed ≤60.5 kph."
        else:
            viol = rainy[~condition]
            expl = f"{len(viol)} violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with a delay of 3 minutes are buses."""
    three_min = df[df["delay_minutes"] == 3]
    if three_min.empty:
        truth = True
        expl = "No routes with 3‑minute delay; condition vacuously true."
    else:
        condition = three_min["vehicle_type"] == "bus"
        truth = condition.all()
        if truth:
            expl = f"All {len(three_min)} routes with 3‑min delay are buses."
        else:
            viol = three_min[~condition]
            expl = f"{len(viol)} violate (vehicle types: {', '.join(viol['vehicle_type'].tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All routes with fuel usage below 15 liters are either trucks or vans."""
    low_fuel = df[df["fuel_used_l"] < 15]
    condition = low_fuel["vehicle_type"].isin(["truck", "van"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_fuel)} low‑fuel routes are trucks or vans."
    else:
        viol = low_fuel[~condition]
        expl = f"{len(viol)} violate (vehicle types: {', '.join(viol['vehicle_type'].tolist())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No van recorded under windy weather has an average speed above 48 kph."""
    subset = df[(df["vehicle_type"] == "van") & (df["weather"] == "windy")]
    condition = subset["avg_speed_kph"] <= 48
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} windy‑van routes have speed ≤48 kph."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The maximum distance traveled by any truck is 121.5 km."""
    trucks = df[df["vehicle_type"] == "truck"]
    if trucks.empty:
        truth = False
        expl = "No truck records to evaluate."
    else:
        max_dist = trucks["distance_km"].max()
        truth = pd.isna(max_dist) == False and abs(max_dist - 121.5) < 1e-6
        expl = f"Maximum truck distance = {max_dist} km."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The shortest distance among buses is 183.3 km."""
    buses = df[df["vehicle_type"] == "bus"]
    if buses.empty:
        truth = False
        expl = "No bus records to evaluate."
    else:
        min_dist = buses["distance_km"].min()
        truth = pd.isna(min_dist) == False and abs(min_dist - 183.3) < 1e-6
        expl = f"Shortest bus distance = {min_dist} km."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Among routes with cloudy weather, the average fuel consumption is less than 30 liters."""
    cloudy = df[df["weather"] == "cloudy"]
    if cloudy.empty:
        truth = False
        expl = "No cloudy routes to evaluate."
    else:
        mean_fuel = cloudy["fuel_used_l"].mean()
        truth = mean_fuel < 30
        expl = f"Mean fuel for cloudy routes = {mean_fuel:.2f} L."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All routes with distance over 200 km have an average speed of at most 65.2 kph."""
    long_routes = df[df["distance_km"] > 200]
    if long_routes.empty:
        truth = True
        expl = "No routes >200 km; condition vacuously true."
    else:
        condition = long_routes["avg_speed_kph"] <= 65.2
        truth = condition.all()
        if truth:
            expl = f"All {len(long_routes)} long routes meet speed ≤65.2 kph."
        else:
            viol = long_routes[~condition]
            expl = f"{len(viol)} violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There are six routes recorded under rain weather."""
    count = (df["weather"] == "rain").sum()
    truth = count == 6
    expl = f"{count} routes recorded with rain weather."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The average delay for vans is greater than the average delay for trucks."""
    vans = df[df["vehicle_type"] == "van"]
    trucks = df[df["vehicle_type"] == "truck"]
    if vans.empty or trucks.empty:
        truth = False
        expl = "Missing van or truck records to compare."
    else:
        van_mean = vans["delay_minutes"].mean()
        truck_mean = trucks["delay_minutes"].mean()
        truth = van_mean > truck_mean
        expl = f"Avg van delay = {van_mean:.2f} min; Avg truck delay = {truck_mean:.2f} min."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_73.csv")

    # Convert numeric columns
    numeric_cols = ["route_id", "distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize string columns
    df["vehicle_type"] = df["vehicle_type"].astype(str).str.lower()
    df["weather"] = df["weather"].astype(str).str.lower()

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
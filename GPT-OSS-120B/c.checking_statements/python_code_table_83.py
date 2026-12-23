import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """All clear-weather routes have an average speed of at least 49.1 kph."""
    clear = df[df["weather"] == "clear"]
    condition = clear["avg_speed_kph"] >= 49.1
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes meet the speed threshold."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """No van has a delay of 30 minutes or more; the maximum van delay is 29 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    max_delay = vans["delay_minutes"].max()
    truth = max_delay < 30
    if truth:
        expl = f"Maximum van delay is {max_delay} minutes (<30)."
    else:
        expl = f"Found van delay of {max_delay} minutes (>=30)."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """Most routes (9 out of 15) have a delay greater than 10 minutes."""
    total = len(df)
    count = (df["delay_minutes"] > 10).sum()
    truth = count >= 9
    expl = f"{count} out of {total} routes have delay >10 minutes."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """All rain-weather routes have an average speed of 65.6 kph or less."""
    rain = df[df["weather"] == "rain"]
    condition = rain["avg_speed_kph"] <= 65.6
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rain routes satisfy the speed limit."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rain routes exceed limit (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """All clear-weather routes have a delay of no more than 26 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes have delay ≤26 minutes."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes exceed delay (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """Every truck in the table has a fuel consumption between 0.114 and 0.211 liters per kilometer."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_consumption"].between(0.114, 0.211, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have consumption within range."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (consumptions: {', '.join(map(str, viol['fuel_consumption'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """There exists at least one van with fuel consumption below 0.08 liters per kilometer."""
    vans = df[df["vehicle_type"] == "van"]
    exists = (vans["fuel_consumption"] < 0.08).any()
    truth = exists
    if truth:
        route = vans[vans["fuel_consumption"] < 0.08].iloc[0]["route_id"]
        expl = f"Van {route} has consumption {vans.loc[vans['route_id']==route, 'fuel_consumption'].iloc[0]:.3f} <0.08."
    else:
        expl = "No van with consumption below 0.08 L/km found."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """There exists a bus with a delay of less than 5 minutes."""
    buses = df[df["vehicle_type"] == "bus"]
    exists = (buses["delay_minutes"] < 5).any()
    truth = exists
    if truth:
        route = buses[buses["delay_minutes"] < 5].iloc[0]["route_id"]
        expl = f"Bus {route} has delay {buses.loc[buses['route_id']==route, 'delay_minutes'].iloc[0]} minutes."
    else:
        expl = "No bus with delay <5 minutes found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """No bus has an average speed exceeding 66 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["avg_speed_kph"] <= 66
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have speed ≤66 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses exceed limit (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """Most vans (5 out of 6) travel at an average speed above 55 kph."""
    vans = df[df["vehicle_type"] == "van"]
    total = len(vans)
    count = (vans["avg_speed_kph"] > 55).sum()
    truth = count >= 5
    expl = f"{count} out of {total} vans have speed >55 kph."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """All routes with a distance greater than 200 km have fuel consumption below 0.23 L/km."""
    long_routes = df[df["distance_km"] > 200]
    condition = long_routes["fuel_consumption"] < 0.23
    truth = condition.all()
    if truth:
        expl = f"All {len(long_routes)} long routes satisfy consumption <0.23 L/km."
    else:
        viol = long_routes[~condition]
        expl = f"{len(viol)} long routes violate (consumptions: {', '.join(map(str, viol['fuel_consumption'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """If a route’s delay is less than 5 minutes, the weather is either clear or cloudy."""
    short_delay = df[df["delay_minutes"] < 5]
    condition = short_delay["weather"].isin(["clear", "cloudy"])
    truth = condition.all()
    if truth:
        expl = f"All {len(short_delay)} short-delay routes have weather clear/cloudy."
    else:
        viol = short_delay[~condition]
        expl = f"{len(viol)} routes violate (weather: {', '.join(viol['weather'].tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """There exists a truck with a delay greater than 20 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    exists = (trucks["delay_minutes"] > 20).any()
    truth = exists
    if truth:
        route = trucks[trucks["delay_minutes"] > 20].iloc[0]["route_id"]
        expl = f"Truck {route} has delay {trucks.loc[trucks['route_id']==route, 'delay_minutes'].iloc[0]} minutes."
    else:
        expl = "No truck with delay >20 minutes found."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """Most routes with rain weather have delays over 10 minutes."""
    rain = df[df["weather"] == "rain"]
    total = len(rain)
    count = (rain["delay_minutes"] > 10).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} rain routes have delay >10 minutes."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """If the vehicle type is truck, the weather is either windy or rain."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["weather"].isin(["windy", "rain"])
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have weather windy or rain."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (weather: {', '.join(viol['weather'].tolist())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """There exists at least one route where fuel used exceeds 50 liters."""
    exists = (df["fuel_used_l"] > 50).any()
    truth = exists
    if truth:
        route = df[df["fuel_used_l"] > 50].iloc[0]["route_id"]
        expl = f"Route {route} uses {df.loc[df['route_id']==route, 'fuel_used_l'].iloc[0]} L (>50)."
    else:
        expl = "No route exceeds 50 L fuel usage."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """All windy-weather routes have an average speed of at least 47.8 kph."""
    windy = df[df["weather"] == "windy"]
    condition = windy["avg_speed_kph"] >= 47.8
    truth = condition.all()
    if truth:
        expl = f"All {len(windy)} windy routes meet speed ≥47.8 kph."
    else:
        viol = windy[~condition]
        expl = f"{len(viol)} windy routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """If a van travels under clear weather, its delay does not exceed 26 minutes."""
    subset = df[(df["vehicle_type"] == "van") & (df["weather"] == "clear")]
    condition = subset["delay_minutes"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} clear-weather vans have delay ≤26 minutes."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} clear-weather vans exceed delay (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """Every bus has a fuel consumption per kilometer greater than 0.11 L/km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["fuel_consumption"] > 0.11
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have consumption >0.11 L/km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (consumptions: {', '.join(map(str, viol['fuel_consumption'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """No route with rain weather has a delay less than 10 minutes."""
    rain = df[df["weather"] == "rain"]
    condition = rain["delay_minutes"] >= 10
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rain routes have delay ≥10 minutes."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rain routes violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_83.csv")
    # Convert numeric columns
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Compute fuel consumption per km
    df["fuel_consumption"] = df["fuel_used_l"] / df["distance_km"]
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
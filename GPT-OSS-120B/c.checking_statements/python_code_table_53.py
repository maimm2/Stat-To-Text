import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. The highest average speed among all routes is 65.7 kph, achieved by a van (route R053004)."""
    max_speed = df["avg_speed_kph"].max()
    condition_speed = max_speed == 65.7
    cond_route = ((df["avg_speed_kph"] == 65.7) &
                  (df["vehicle_type"] == "van") &
                  (df["route_id"] == "R053004")).any()
    truth = condition_speed and cond_route
    if truth:
        expl = f"Maximum speed is 65.7 kph and route R053004 (van) attains it."
    else:
        expl = f"Maximum speed is {max_speed} kph; condition met: {condition_speed}, van route R053004 with 65.7 kph present: {cond_route}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one route with a delay of 22 minutes (routes R053011 and R053014)."""
    cond = (df["delay_minutes"] == 22).any()
    truth = cond
    if truth:
        routes = df.loc[df["delay_minutes"] == 22, "route_id"].tolist()
        expl = f"Routes with 22‑min delay: {', '.join(routes)}."
    else:
        expl = "No route has a 22‑minute delay."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most routes (9 out of 15) have a delay of at least 15 minutes."""
    total = len(df)
    count = (df["delay_minutes"] >= 15).sum()
    truth = count == 9
    expl = f"{count} out of {total} routes have delay ≥15 min."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If the weather is rain, the average speed never exceeds 52.5 kph."""
    rainy = df[df["weather"] == "rain"]
    if rainy.empty:
        truth = True
        expl = "No rainy routes to check."
    else:
        max_speed = rainy["avg_speed_kph"].max()
        truth = max_speed <= 52.5
        expl = f"Maximum speed on rainy routes is {max_speed} kph."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All bus routes use at least 21.1 liters of fuel."""
    buses = df[df["vehicle_type"] == "bus"]
    if buses.empty:
        truth = True
        expl = "No bus routes present."
    else:
        min_fuel = buses["fuel_used_l"].min()
        truth = (buses["fuel_used_l"] >= 21.1).all()
        expl = f"Minimum fuel among buses is {min_fuel} L."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Every route longer than 200 km has an average speed between 45.8 kph and 65.7 kph."""
    long_routes = df[df["distance_km"] > 200]
    if long_routes.empty:
        truth = True
        expl = "No routes longer than 200 km."
    else:
        between = long_routes["avg_speed_kph"].between(45.8, 65.7, inclusive="both")
        truth = between.all()
        viol = long_routes[~between]
        if truth:
            expl = f"All {len(long_routes)} long routes satisfy the speed range."
        else:
            expl = f"{len(viol)} long routes violate the range (ids: {', '.join(viol['route_id'])})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with clear weather have an average speed of at least 45.8 kph."""
    clear = df[df["weather"] == "clear"]
    if clear.empty:
        truth = True
        expl = "No clear‑weather routes."
    else:
        truth = (clear["avg_speed_kph"] >= 45.8).all()
        min_speed = clear["avg_speed_kph"].min()
        expl = f"Minimum speed on clear routes is {min_speed} kph."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There is at least one van with a distance under 70 km (routes R053003 and R053004)."""
    cond = ((df["vehicle_type"] == "van") & (df["distance_km"] < 70)).any()
    truth = cond
    if truth:
        routes = df.loc[(df["vehicle_type"] == "van") & (df["distance_km"] < 70), "route_id"].tolist()
        expl = f"Vans under 70 km: {', '.join(routes)}."
    else:
        expl = "No van under 70 km found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No truck has a delay of less than 13 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    if trucks.empty:
        truth = True
        expl = "No truck routes."
    else:
        min_delay = trucks["delay_minutes"].min()
        truth = (trucks["delay_minutes"] >= 13).all()
        expl = f"Minimum truck delay is {min_delay} min."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The majority of routes (10 out of 15) consume more than 20 liters of fuel."""
    total = len(df)
    count = (df["fuel_used_l"] > 20).sum()
    truth = count == 10
    expl = f"{count} out of {total} routes use >20 L."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If the weather is windy, at least one route records an average speed above 60 kph (route R053002)."""
    windy = df[df["weather"] == "windy"]
    if windy.empty:
        truth = True
        expl = "No windy routes."
    else:
        cond = (windy["avg_speed_kph"] > 60).any()
        truth = cond
        if cond:
            routes = windy.loc[windy["avg_speed_kph"] > 60, "route_id"].tolist()
            expl = f"Windy routes above 60 kph: {', '.join(routes)}."
        else:
            expl = "No windy route exceeds 60 kph."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vans experience a delay of no more than 20 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    if vans.empty:
        truth = True
        expl = "No van routes."
    else:
        max_delay = vans["delay_minutes"].max()
        truth = (vans["delay_minutes"] <= 20).all()
        expl = f"Maximum van delay is {max_delay} min."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists a route that used exactly 14.1 liters of fuel (route R053015)."""
    cond = (df["fuel_used_l"] == 14.1).any()
    truth = cond
    if truth:
        route = df.loc[df["fuel_used_l"] == 14.1, "route_id"].iloc[0]
        expl = f"Route {route} uses exactly 14.1 L."
    else:
        expl = "No route uses exactly 14.1 L."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All routes shorter than 100 km have an average speed below 66 kph."""
    short = df[df["distance_km"] < 100]
    if short.empty:
        truth = True
        expl = "No routes shorter than 100 km."
    else:
        max_speed = short["avg_speed_kph"].max()
        truth = (short["avg_speed_kph"] < 66).all()
        expl = f"Maximum speed among short routes is {max_speed} kph."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No bus route has a delay of less than 4 minutes."""
    buses = df[df["vehicle_type"] == "bus"]
    if buses.empty:
        truth = True
        expl = "No bus routes."
    else:
        min_delay = buses["delay_minutes"].min()
        truth = (buses["delay_minutes"] >= 4).all()
        expl = f"Minimum bus delay is {min_delay} min."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If fuel consumption exceeds 40 liters, the distance is at least 180 km."""
    high_fuel = df[df["fuel_used_l"] > 40]
    if high_fuel.empty:
        truth = True
        expl = "No route uses >40 L."
    else:
        min_dist = high_fuel["distance_km"].min()
        truth = (high_fuel["distance_km"] >= 180).all()
        expl = f"Minimum distance among high‑fuel routes is {min_dist} km."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All rainy routes have a delay of at least 3 minutes."""
    rainy = df[df["weather"] == "rain"]
    if rainy.empty:
        truth = True
        expl = "No rainy routes."
    else:
        min_delay = rainy["delay_minutes"].min()
        truth = (rainy["delay_minutes"] >= 3).all()
        expl = f"Minimum rainy‑route delay is {min_delay} min."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Every truck uses less than 47 liters of fuel."""
    trucks = df[df["vehicle_type"] == "truck"]
    if trucks.empty:
        truth = True
        expl = "No truck routes."
    else:
        max_fuel = trucks["fuel_used_l"].max()
        truth = (trucks["fuel_used_l"] < 47).all()
        expl = f"Maximum truck fuel consumption is {max_fuel} L."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There is at least one clear‑weather route with a delay of 22 minutes (route R053011)."""
    cond = ((df["weather"] == "clear") & (df["delay_minutes"] == 22)).any()
    truth = cond
    if truth:
        route = df.loc[(df["weather"] == "clear") & (df["delay_minutes"] == 22), "route_id"].iloc[0]
        expl = f"Route {route} satisfies the condition."
    else:
        expl = "No clear‑weather route with 22‑min delay found."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all routes, if the vehicle type is truck then the average speed is between 49.8 kph and 61.5 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    if trucks.empty:
        truth = True
        expl = "No truck routes."
    else:
        between = trucks["avg_speed_kph"].between(49.8, 61.5, inclusive="both")
        truth = between.all()
        viol = trucks[~between]
        if truth:
            expl = f"All {len(trucks)} trucks have speed within 49.8‑61.5 kph."
        else:
            expl = f"{len(viol)} trucks violate the range (ids: {', '.join(viol['route_id'])})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_53.csv")
    # Convert numeric columns safely
    for col in ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]:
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
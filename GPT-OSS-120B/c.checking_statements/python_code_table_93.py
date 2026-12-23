import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all routes where the weather is clear, the vehicle type is truck."""
    subset = df[df["weather"] == "clear"]
    condition = subset["vehicle_type"] == "truck"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} clear-weather routes are trucks."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} clear-weather routes are not trucks (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one van with an average speed greater than 60 kph."""
    condition = (df["vehicle_type"] == "van") & (df["avg_speed_kph"] > 60)
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} van(s) have avg speed >60 kph."
    else:
        expl = "No van has avg speed >60 kph."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most bus routes have an average speed between 55 kph and 58 kph."""
    bus = df[df["vehicle_type"] == "bus"]
    total = len(bus)
    if total == 0:
        return False, "No bus routes to evaluate."
    within = bus["avg_speed_kph"].between(55, 58, inclusive="both")
    prop = within.mean()
    truth = prop > 0.5
    expl = f"{within.sum()}/{total} ({prop:.1%}) bus routes are within 55-58 kph."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If the vehicle type is truck, then the route distance is at least 111.6 km."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["distance_km"] >= 111.6
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks travel >=111.6 km."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} truck(s) travel less than 111.6 km (min distance: {viol['distance_km'].min()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No van route has a delay of more than 30 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["delay_minutes"] <= 30
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have delay ≤30 minutes."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} van(s) exceed 30 min delay (max delay: {viol['delay_minutes'].max()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one bus route that used less than 15 liters of fuel."""
    condition = (df["vehicle_type"] == "bus") & (df["fuel_used_l"] < 15)
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} bus route(s) used <15 liters of fuel."
    else:
        expl = "No bus route used <15 liters of fuel."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with rain as the weather have delays of at most 28 minutes."""
    rain = df[df["weather"] == "rain"]
    condition = rain["delay_minutes"] <= 28
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rainy routes have delay ≤28 minutes."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rainy route(s) exceed 28 min delay (max delay: {viol['delay_minutes'].max()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a route used more than 45 liters of fuel, then the vehicle type is bus."""
    high_fuel = df[df["fuel_used_l"] > 45]
    condition = high_fuel["vehicle_type"] == "bus"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fuel)} routes using >45 L are buses."
    else:
        viol = high_fuel[~condition]
        expl = f"{len(viol)} route(s) using >45 L are not buses (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one truck route with a delay of exactly 28 minutes."""
    condition = (df["vehicle_type"] == "truck") & (df["delay_minutes"] == 28)
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} truck route(s) have exactly 28 min delay."
    else:
        expl = "No truck route has exactly 28 min delay."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most windy‑weather routes have an average speed above 55 kph."""
    windy = df[df["weather"] == "windy"]
    total = len(windy)
    if total == 0:
        return False, "No windy-weather routes to evaluate."
    fast = windy["avg_speed_kph"] > 55
    prop = fast.mean()
    truth = prop > 0.5
    expl = f"{fast.sum()}/{total} ({prop:.1%}) windy routes exceed 55 kph."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All vans traveled a distance greater than 90 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans travel >90 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} van(s) travel ≤90 km (min distance: {viol['distance_km'].min()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a route’s delay is 28 minutes, then the weather is either rain or clear."""
    delay_28 = df[df["delay_minutes"] == 28]
    condition = delay_28["weather"].isin(["rain", "clear"])
    truth = condition.all()
    if truth:
        expl = f"All {len(delay_28)} routes with 28 min delay have weather rain or clear."
    else:
        viol = delay_28[~condition]
        expl = f"{len(viol)} route(s) with 28 min delay have other weather (e.g., {', '.join(viol['weather'].unique())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one bus route with a distance shorter than 120 km."""
    condition = (df["vehicle_type"] == "bus") & (df["distance_km"] < 120)
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} bus route(s) have distance <120 km."
    else:
        expl = "No bus route has distance <120 km."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No truck route used more than 40 liters of fuel."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] <= 40
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks used ≤40 L of fuel."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} truck(s) used >40 L (max used: {viol['fuel_used_l'].max()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All routes with an average speed above 60 kph are vans."""
    fast = df[df["avg_speed_kph"] > 60]
    condition = fast["vehicle_type"] == "van"
    truth = condition.all()
    if truth:
        expl = f"All {len(fast)} routes >60 kph are vans."
    else:
        viol = fast[~condition]
        expl = f"{len(viol)} fast route(s) are not vans (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most routes experienced a delay of 15 minutes or less."""
    total = len(df)
    if total == 0:
        return False, "Dataset is empty."
    quick = df["delay_minutes"] <= 15
    prop = quick.mean()
    truth = prop > 0.5
    expl = f"{quick.sum()}/{total} ({prop:.1%}) routes have delay ≤15 min."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a bus route is longer than 200 km, then it used less than 40 liters of fuel."""
    long_buses = df[(df["vehicle_type"] == "bus") & (df["distance_km"] > 200)]
    condition = long_buses["fuel_used_l"] < 40
    truth = condition.all()
    if truth:
        expl = f"All {len(long_buses)} long bus routes used <40 L."
    else:
        viol = long_buses[~condition]
        expl = f"{len(viol)} long bus route(s) used ≥40 L (max used: {viol['fuel_used_l'].max()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one rainy route that used more than 45 liters of fuel."""
    condition = (df["weather"] == "rain") & (df["fuel_used_l"] > 45)
    truth = condition.any()
    if truth:
        cnt = condition.sum()
        expl = f"{cnt} rainy route(s) used >45 L of fuel."
    else:
        expl = "No rainy route used >45 L of fuel."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All routes shorter than 100 km are vans."""
    short = df[df["distance_km"] < 100]
    condition = short["vehicle_type"] == "van"
    truth = condition.all()
    if truth:
        expl = f"All {len(short)} short routes are vans."
    else:
        viol = short[~condition]
        expl = f"{len(viol)} short route(s) are not vans (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most vans have an average speed above 52 kph."""
    vans = df[df["vehicle_type"] == "van"]
    total = len(vans)
    if total == 0:
        return False, "No van routes to evaluate."
    fast = vans["avg_speed_kph"] > 52
    prop = fast.mean()
    truth = prop > 0.5
    expl = f"{fast.sum()}/{total} ({prop:.1%}) vans exceed 52 kph."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_93.csv")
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
import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks use more than 10 liters of fuel."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    condition = trucks["fuel_used_l"] > 10
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks use more than 10 liters of fuel."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All buses travel faster than 50 kph."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["avg_speed_kph"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses travel faster than 50 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All vans travel at speeds below 62 kph."""
    vans = df[df["vehicle_type"].str.lower() == "van"]
    condition = vans["avg_speed_kph"] < 62
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans travel below 62 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All trucks experience delays under 20 minutes."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    condition = trucks["delay_minutes"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have delays under 20 minutes."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All buses experience delays over 10 minutes."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["delay_minutes"] > 10
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have delays over 10 minutes."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vans have delays under 30 minutes."""
    vans = df[df["vehicle_type"].str.lower() == "van"]
    condition = vans["delay_minutes"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have delays under 30 minutes."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes longer than 200 km have delays exceeding 15 minutes."""
    long_routes = df[df["distance_km"] > 200]
    condition = long_routes["delay_minutes"] > 15
    truth = condition.all()
    if truth:
        expl = f"All {len(long_routes)} routes longer than 200 km have delays exceeding 15 minutes."
    else:
        viol = long_routes[~condition]
        expl = f"{len(viol)} routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All routes shorter than 120 km travel faster than 48 kph."""
    short_routes = df[df["distance_km"] < 120]
    condition = short_routes["avg_speed_kph"] > 48
    truth = condition.all()
    if truth:
        expl = f"All {len(short_routes)} routes shorter than 120 km travel faster than 48 kph."
    else:
        viol = short_routes[~condition]
        expl = f"{len(viol)} routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All clear weather routes cover distances under 150 km."""
    clear = df[df["weather"].str.lower() == "clear"]
    condition = clear["distance_km"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes cover distances under 150 km."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All clear weather routes consume less than 45 liters of fuel."""
    clear = df[df["weather"].str.lower() == "clear"]
    condition = clear["fuel_used_l"] < 45
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes consume less than 45 liters of fuel."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All clear weather routes have average speeds between 48.7 and 64.8 kph."""
    clear = df[df["weather"].str.lower() == "clear"]
    condition = clear["avg_speed_kph"].between(48.7, 64.8, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes have average speeds between 48.7 and 64.8 kph."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All rainy weather routes cover distances over 100 km."""
    rainy = df[df["weather"].str.lower() == "rainy"]
    condition = rainy["distance_km"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes cover distances over 100 km."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All rainy weather routes travel at speeds no greater than 65.5 kph."""
    rainy = df[df["weather"].str.lower() == "rainy"]
    condition = rainy["avg_speed_kph"] <= 65.5
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes travel at speeds no greater than 65.5 kph."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All rainy weather routes have delays less than 30 minutes."""
    rainy = df[df["weather"].str.lower() == "rainy"]
    condition = rainy["delay_minutes"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes have delays less than 30 minutes."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All cloudy weather routes travel below 65 kph."""
    cloudy = df[df["weather"].str.lower() == "cloudy"]
    condition = cloudy["avg_speed_kph"] < 65
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy weather routes travel below 65 kph."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} cloudy weather routes violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All cloudy weather routes consume less than 45 liters of fuel."""
    cloudy = df[df["weather"].str.lower() == "cloudy"]
    condition = cloudy["fuel_used_l"] < 45
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy weather routes consume less than 45 liters of fuel."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} cloudy weather routes violate the rule (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most bus routes have delays exceeding 20 minutes."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    if len(buses) == 0:
        truth = True
        expl = "No bus routes to evaluate; vacuously true."
    else:
        condition = buses["delay_minutes"] > 20
        proportion = condition.sum() / len(buses)
        truth = proportion > 0.5
        if truth:
            expl = f"{proportion*100:.1f}% of {len(buses)} bus routes have delays exceeding 20 minutes."
        else:
            expl = f"{proportion*100:.1f}% of {len(buses)} bus routes have delays exceeding 20 minutes, which is not a majority."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one route with weather windy."""
    windy = df[df["weather"].str.lower() == "windy"]
    truth = not windy.empty
    if truth:
        expl = f"Found {len(windy)} windy weather route(s)."
    else:
        expl = "No routes with windy weather found."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a route is a truck, then its distance is between 91.6 km and 226.2 km."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    condition = trucks["distance_km"].between(91.6, 226.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have distances between 91.6 km and 226.2 km."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a route is a bus, then its fuel consumption is between 7.5 and 32.6 liters."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["fuel_used_l"].between(7.5, 32.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have fuel consumption between 7.5 and 32.6 liters."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule (fuel used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_33.csv")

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
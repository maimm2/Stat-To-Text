import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks travel at speeds greater than 46 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] > 46
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have avg_speed > 46 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All buses travel at speeds greater than 49 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["avg_speed_kph"] > 49
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have avg_speed > 49 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All vans travel at speeds greater than 49 kph."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["avg_speed_kph"] > 49
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have avg_speed > 49 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All clear weather routes have delay at most 17 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 17
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes have delay <= 17 minutes."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (delay: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All clear weather routes have fuel usage less than 35 liters."""
    clear = df[df["weather"] == "clear"]
    condition = clear["fuel_used_l"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes have fuel_used_l < 35 liters."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (fuel_used_l: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All clear weather routes have distance less than 200 km."""
    clear = df[df["weather"] == "clear"]
    condition = clear["distance_km"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes have distance_km < 200 km."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (distance_km: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All rainy weather routes use more than 10 liters of fuel."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["fuel_used_l"] > 10
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes use > 10 liters of fuel."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (fuel_used_l: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All rainy weather routes have avg_speed greater than 45 kph."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["avg_speed_kph"] > 45
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes have avg_speed > 45 kph."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All rainy weather routes have delay at most 25 minutes."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["delay_minutes"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes have delay <= 25 minutes."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (delay: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All rainy weather routes use at most 55 liters of fuel."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["fuel_used_l"] <= 55
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes use <= 55 liters of fuel."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (fuel_used_l: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All rainy weather routes have avg_speed at most 64 kph."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["avg_speed_kph"] <= 64
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy weather routes have avg_speed <= 64 kph."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy weather routes violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with avg_speed greater than 60 kph have delay at most 25 minutes."""
    high_speed = df[df["avg_speed_kph"] > 60]
    condition = high_speed["delay_minutes"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(high_speed)} routes with avg_speed > 60 kph have delay <= 25 minutes."
    else:
        viol = high_speed[~condition]
        expl = f"{len(viol)} routes violate the rule (delay: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All routes with distance less than 110 km have delay at most 20 minutes."""
    short = df[df["distance_km"] < 110]
    condition = short["delay_minutes"] <= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(short)} routes with distance < 110 km have delay <= 20 minutes."
    else:
        viol = short[~condition]
        expl = f"{len(viol)} routes violate the rule (delay: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All routes with delay greater than 20 minutes have distance greater than 150 km."""
    long_delay = df[df["delay_minutes"] > 20]
    condition = long_delay["distance_km"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(long_delay)} routes with delay > 20 minutes have distance > 150 km."
    else:
        viol = long_delay[~condition]
        expl = f"{len(viol)} routes violate the rule (distance_km: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All routes with delay greater than 20 minutes have avg_speed greater than 50 kph."""
    long_delay = df[df["delay_minutes"] > 20]
    condition = long_delay["avg_speed_kph"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(long_delay)} routes with delay > 20 minutes have avg_speed > 50 kph."
    else:
        viol = long_delay[~condition]
        expl = f"{len(viol)} routes violate the rule (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All routes with distance greater than 200 km use more than 40 liters of fuel."""
    long_dist = df[df["distance_km"] > 200]
    condition = long_dist["fuel_used_l"] > 40
    truth = condition.all()
    if truth:
        expl = f"All {len(long_dist)} routes with distance > 200 km use > 40 liters of fuel."
    else:
        viol = long_dist[~condition]
        expl = f"{len(viol)} routes violate the rule (fuel_used_l: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one truck route that uses more than 50 liters of fuel."""
    trucks = df[(df["vehicle_type"] == "truck") & (df["fuel_used_l"] > 50)]
    truth = not trucks.empty
    if truth:
        expl = f"Found {len(trucks)} truck(s) using > 50 liters of fuel."
    else:
        expl = "No truck route uses > 50 liters of fuel."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one bus route that has a delay of 12 minutes."""
    buses = df[(df["vehicle_type"] == "bus") & (df["delay_minutes"] == 12)]
    truth = not buses.empty
    if truth:
        expl = f"Found {len(buses)} bus route(s) with delay 12 minutes."
    else:
        expl = "No bus route has a delay of 12 minutes."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one van route that has a distance less than 110 km."""
    vans = df[(df["vehicle_type"] == "van") & (df["distance_km"] < 110)]
    truth = not vans.empty
    if truth:
        expl = f"Found {len(vans)} van route(s) with distance < 110 km."
    else:
        expl = "No van route has a distance less than 110 km."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No route with weather clear has a delay greater than 17 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 17
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear weather routes have delay <= 17 minutes."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear weather routes violate the rule (delay: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_23.csv")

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
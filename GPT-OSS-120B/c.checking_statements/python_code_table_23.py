import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df):
    """1. All trucks have an average speed of at least 46.4 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] >= 46.4
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have avg_speed >= 46.4 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (avg_speed values: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_2(df):
    """2. All trucks have a delay of no more than 26 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["delay_minutes"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have delay <= 26 minutes."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_3(df):
    """3. There exists at least one van that traveled over 200 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] > 200
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} van(s) with distance > 200 km."
    else:
        expl = "No van traveled over 200 km."
    return truth, expl

def stmt_4(df):
    """4. Most buses have an average speed above 53 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    if len(buses) == 0:
        return False, "No bus records to evaluate."
    condition = buses["avg_speed_kph"] > 53
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(buses)} buses ({proportion:.1%}) have avg_speed > 53 kph."
    return truth, expl

def stmt_5(df):
    """5. No clear-weather route has a delay exceeding 20 minutes."""
    clear = df[df["weather"] == "clear"]
    condition = clear["delay_minutes"] <= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have delay <= 20 minutes."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear-weather routes violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_6(df):
    """6. If the weather is rainy, the average speed does not exceed 62.8 kph."""
    rainy = df[df["weather"] == "rainy"]
    condition = rainy["avg_speed_kph"] <= 62.8
    truth = condition.all()
    if truth:
        expl = f"All {len(rainy)} rainy routes have avg_speed <= 62.8 kph."
    else:
        viol = rainy[~condition]
        expl = f"{len(viol)} rainy routes violate (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_7(df):
    """7. If the vehicle is a van, the fuel used is at least 21 liters."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["fuel_used_l"] >= 21
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans use >= 21 liters of fuel."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (fuel_used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_8(df):
    """8. All buses travel a distance of at least 122.4 km."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["distance_km"] >= 122.4
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have distance >= 122.4 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_9(df):
    """9. There exists at least one truck with fuel usage below 10 liters."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] < 10
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} truck(s) with fuel_used < 10 liters."
    else:
        expl = "No truck uses less than 10 liters of fuel."
    return truth, expl

def stmt_10(df):
    """10. The majority of routes experienced rain."""
    total = len(df)
    rainy = df["weather"] == "rainy"
    proportion = rainy.mean()
    truth = proportion > 0.5
    expl = f"{rainy.sum()} out of {total} routes ({proportion:.1%}) are rainy."
    return truth, expl

def stmt_11(df):
    """11. No van route has a delay of more than 20 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["delay_minutes"] <= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have delay <= 20 minutes."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_12(df):
    """12. If the average speed exceeds 63 kph, the vehicle is a van."""
    fast = df[df["avg_speed_kph"] > 63]
    condition = fast["vehicle_type"] == "van"
    truth = condition.all()
    if truth:
        expl = f"All {len(fast)} fast routes (>63 kph) are vans."
    else:
        viol = fast[~condition]
        expl = f"{len(viol)} fast routes are not vans (vehicle types: {', '.join(viol['vehicle_type'].tolist())})."
    return truth, expl

def stmt_13(df):
    """13. All routes with clear weather have a distance less than 200 km."""
    clear = df[df["weather"] == "clear"]
    condition = clear["distance_km"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear-weather routes have distance < 200 km."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear-weather routes violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_14(df):
    """14. There exists at least one bus with fuel usage below 10 liters."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["fuel_used_l"] < 10
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} bus(es) with fuel_used < 10 liters."
    else:
        expl = "No bus uses less than 10 liters of fuel."
    return truth, expl

def stmt_15(df):
    """15. More than half of the trucks have a delay of 15 minutes or more."""
    trucks = df[df["vehicle_type"] == "truck"]
    if len(trucks) == 0:
        return False, "No truck records to evaluate."
    condition = trucks["delay_minutes"] >= 15
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(trucks)} trucks ({proportion:.1%}) have delay >= 15 minutes."
    return truth, expl

def stmt_16(df):
    """16. If the weather is cloudy, the delay is at most 26 minutes."""
    cloudy = df[df["weather"] == "cloudy"]
    condition = cloudy["delay_minutes"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(cloudy)} cloudy routes have delay <= 26 minutes."
    else:
        viol = cloudy[~condition]
        expl = f"{len(viol)} cloudy routes violate (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_17(df):
    """17. All vans traveled a distance greater than 100 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have distance > 100 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_18(df):
    """18. There exists at least one bus with a delay of exactly 25 minutes."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["delay_minutes"] == 25
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} bus(es) with delay exactly 25 minutes."
    else:
        expl = "No bus has a delay of exactly 25 minutes."
    return truth, expl

def stmt_19(df):
    """19. No truck has a fuel consumption above 60 liters."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["fuel_used_l"] <= 60
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have fuel_used <= 60 liters."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate (fuel_used: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_20(df):
    """20. If the vehicle type is bus, the average speed is at least 49.3 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    condition = buses["avg_speed_kph"] >= 49.3
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have avg_speed >= 49.3 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate (avg_speed: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_23.csv")
    # Standardize string columns
    df["vehicle_type"] = df["vehicle_type"].astype(str).str.lower()
    df["weather"] = df["weather"].astype(str).str.lower()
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
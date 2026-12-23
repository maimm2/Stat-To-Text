import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vans travel more than 70 km."""
    vans = df[df["vehicle_type"].str.lower() == "van"]
    condition = vans["distance_km"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans travel >70 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All trucks have average speed between 47 and 65 kph."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    condition = trucks["avg_speed_kph"].between(47, 65, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have avg speed between 47 and 65 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one route with distance greater than 200 km."""
    truth = (df["distance_km"] > 200).any()
    if truth:
        expl = f"At least one route has distance >200 km."
    else:
        expl = "No route has distance >200 km."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All routes longer than 200 km are operated by vans or trucks."""
    long_routes = df[df["distance_km"] > 200]
    condition = long_routes["vehicle_type"].str.lower().isin(["van", "truck"])
    truth = condition.all()
    if truth:
        expl = f"All {len(long_routes)} routes >200 km are vans or trucks."
    else:
        viol = long_routes[~condition]
        expl = f"{len(viol)} routes >200 km are not vans or trucks (types: {', '.join(viol['vehicle_type'].unique()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most vans use more than 30 liters of fuel."""
    vans = df[df["vehicle_type"].str.lower() == "van"]
    if len(vans) == 0:
        truth = True
        expl = "No vans present; statement considered true."
    else:
        count = (vans["fuel_used_l"] > 30).sum()
        truth = count > len(vans) / 2
        if truth:
            expl = f"{count} out of {len(vans)} vans use >30 liters."
        else:
            expl = f"Only {count} out of {len(vans)} vans use >30 liters."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All buses have average speed between 45 and 59 kph."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["avg_speed_kph"].between(45, 59, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have avg speed between 45 and 59 kph."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses violate the rule (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists a bus that uses less than 10 liters of fuel."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    truth = (buses["fuel_used_l"] < 10).any()
    if truth:
        expl = "At least one bus uses <10 liters of fuel."
    else:
        expl = "No bus uses <10 liters of fuel."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The only route with delay less than 5 minutes is a van."""
    low_delay = df[df["delay_minutes"] < 5]
    truth = not low_delay.empty and low_delay["vehicle_type"].str.lower().eq("van").all()
    if truth:
        expl = f"All {len(low_delay)} routes with delay <5 min are vans."
    else:
        if low_delay.empty:
            expl = "No route has delay <5 min."
        else:
            viol = low_delay[~low_delay["vehicle_type"].str.lower().eq("van")]
            expl = f"{len(viol)} routes with delay <5 min are not vans (types: {', '.join(viol['vehicle_type'].unique()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists a truck with average speed greater than 60 kph."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    truth = (trucks["avg_speed_kph"] > 60).any()
    if truth:
        expl = "At least one truck has avg speed >60 kph."
    else:
        expl = "No truck has avg speed >60 kph."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All routes with delay over 25 minutes have weather windy."""
    delayed = df[df["delay_minutes"] > 25]
    condition = delayed["weather"].str.lower() == "windy"
    truth = condition.all()
    if truth:
        expl = f"All {len(delayed)} routes with delay >25 min have windy weather."
    else:
        viol = delayed[~condition]
        expl = f"{len(viol)} routes with delay >25 min do not have windy weather (weathers: {', '.join(viol['weather'].unique()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a rainy route with delay greater than 20 minutes."""
    rainy = df[df["weather"].str.lower() == "rainy"]
    truth = (rainy["delay_minutes"] > 20).any()
    if truth:
        expl = "At least one rainy route has delay >20 min."
    else:
        expl = "No rainy route has delay >20 min."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with vehicle type truck have fuel used less than or equal to 27.2 liters."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    condition = trucks["fuel_used_l"] <= 27.2
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks use <=27.2 liters."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks use >27.2 liters (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All routes with vehicle type bus have fuel used less than 40 liters."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["fuel_used_l"] < 40
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses use <40 liters."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses use >=40 liters (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All routes with vehicle type van have average speed greater than 50 kph."""
    vans = df[df["vehicle_type"].str.lower() == "van"]
    condition = vans["avg_speed_kph"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have avg speed >50 kph."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans have avg speed <=50 kph (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists a clear route with average speed less than 50 kph."""
    clear = df[df["weather"].str.lower() == "clear"]
    truth = (clear["avg_speed_kph"] < 50).any()
    if truth:
        expl = "At least one clear route has avg speed <50 kph."
    else:
        expl = "No clear route has avg speed <50 kph."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All routes with vehicle type bus have distance less than 140 km."""
    buses = df[df["vehicle_type"].str.lower() == "bus"]
    condition = buses["distance_km"] < 140
    truth = condition.all()
    if truth:
        expl = f"All {len(buses)} buses have distance <140 km."
    else:
        viol = buses[~condition]
        expl = f"{len(viol)} buses have distance >=140 km (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists a truck with distance greater than 200 km."""
    trucks = df[df["vehicle_type"].str.lower() == "truck"]
    truth = (trucks["distance_km"] > 200).any()
    if truth:
        expl = "At least one truck has distance >200 km."
    else:
        expl = "No truck has distance >200 km."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All routes with distance greater than 200 km have delay less than or equal to 20 minutes."""
    long = df[df["distance_km"] > 200]
    condition = long["delay_minutes"] <= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(long)} routes >200 km have delay <=20 min."
    else:
        viol = long[~condition]
        expl = f"{len(viol)} routes >200 km have delay >20 min (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All routes with distance greater than 200 km have fuel used less than 30 liters."""
    long = df[df["distance_km"] > 200]
    condition = long["fuel_used_l"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(long)} routes >200 km use <30 liters."
    else:
        viol = long[~condition]
        expl = f"{len(viol)} routes >200 km use >=30 liters (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All routes with distance greater than 200 km have weather either rainy or clear."""
    long = df[df["distance_km"] > 200]
    condition = long["weather"].str.lower().isin(["rainy", "clear"])
    truth = condition.all()
    if truth:
        expl = f"All {len(long)} routes >200 km have weather rainy or clear."
    else:
        viol = long[~condition]
        expl = f"{len(viol)} routes >200 km have other weather (weathers: {', '.join(viol['weather'].unique()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_63.csv")

    # Convert numeric columns safely
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ensure vehicle_type and weather are strings
    df["vehicle_type"] = df["vehicle_type"].astype(str)
    df["weather"] = df["weather"].astype(str)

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
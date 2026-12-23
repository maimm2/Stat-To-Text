import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_str(series: pd.Series) -> pd.Series:
    return series.astype(str).str.strip().str.lower()

def stmt_1(df: pd.DataFrame):
    """1. All routes recorded under windy weather are for vans."""
    windy = df[normalize_str(df["weather"]) == "windy"]
    non_van = windy[normalize_str(windy["vehicle_type"]) != "van"]
    truth = non_van.empty
    if truth:
        expl = f"All {len(windy)} windy routes are vans."
    else:
        expl = f"{len(non_van)} windy routes are not vans (vehicle types: {', '.join(non_van['vehicle_type'].unique())})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No bus routes have a delay of less than 13 minutes."""
    viol = df[(normalize_str(df["vehicle_type"]) == "bus") & (df["delay_minutes"] < 13)]
    truth = viol.empty
    if truth:
        expl = "No bus route has delay < 13 minutes."
    else:
        expl = f"{len(viol)} bus routes violate the rule (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The fastest truck (64.8 kph) is slower than the fastest bus (65.5 kph)."""
    trucks = df[normalize_str(df["vehicle_type"]) == "truck"]
    buses = df[normalize_str(df["vehicle_type"]) == "bus"]
    max_truck = trucks["avg_speed_kph"].max()
    max_bus = buses["avg_speed_kph"].max()
    truth = pd.notna(max_truck) and pd.notna(max_bus) and (max_truck < max_bus)
    expl = f"Fastest truck: {max_truck} kph; Fastest bus: {max_bus} kph."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All vans have a delay of at least 4 minutes."""
    vans = df[normalize_str(df["vehicle_type"]) == "van"]
    viol = vans[vans["delay_minutes"] < 4]
    truth = viol.empty
    if truth:
        expl = f"All {len(vans)} vans have delay ≥ 4 minutes."
    else:
        expl = f"{len(viol)} vans have delay < 4 minutes (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one truck with fuel consumption below 15 liters."""
    trucks = df[normalize_str(df["vehicle_type"]) == "truck"]
    exists = (trucks["fuel_used_l"] < 15).any()
    truth = bool(exists)
    if truth:
        count = (trucks["fuel_used_l"] < 15).sum()
        expl = f"{count} truck(s) have fuel consumption < 15 L."
    else:
        expl = "No truck has fuel consumption < 15 L."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The number of routes with rain weather is greater than the number with clear weather."""
    rain_cnt = (normalize_str(df["weather"]) == "rain").sum()
    clear_cnt = (normalize_str(df["weather"]) == "clear").sum()
    truth = rain_cnt > clear_cnt
    expl = f"Rain routes: {rain_cnt}; Clear routes: {clear_cnt}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with distance less than 100 km are trucks."""
    short = df[df["distance_km"] < 100]
    viol = short[normalize_str(short["vehicle_type"]) != "truck"]
    truth = viol.empty
    if truth:
        expl = f"All {len(short)} routes <100 km are trucks."
    else:
        expl = f"{len(viol)} routes <100 km are not trucks (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No route recorded under clear weather has a delay exceeding 14 minutes."""
    viol = df[(normalize_str(df["weather"]) == "clear") & (df["delay_minutes"] > 14)]
    truth = viol.empty
    if truth:
        expl = "No clear-weather route exceeds 14 minutes delay."
    else:
        expl = f"{len(viol)} clear-weather routes exceed 14 minutes (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The van with the highest fuel usage (40.3 liters) also has the longest delay among vans (27 minutes)."""
    vans = df[normalize_str(df["vehicle_type"]) == "van"]
    if vans.empty:
        return False, "No van records found."
    max_fuel = vans["fuel_used_l"].max()
    van_max_fuel = vans[vans["fuel_used_l"] == max_fuel]
    max_delay_van = vans["delay_minutes"].max()
    truth = (van_max_fuel["delay_minutes"] == max_delay_van).all()
    expl = f"Van max fuel: {max_fuel} L (delay {van_max_fuel['delay_minutes'].iloc[0]} min); Max van delay: {max_delay_van} min."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Trucks have, on average, higher fuel consumption than buses."""
    trucks = df[normalize_str(df["vehicle_type"]) == "truck"]
    buses = df[normalize_str(df["vehicle_type"]) == "bus"]
    if trucks.empty or buses.empty:
        return False, "Missing truck or bus data."
    mean_truck = trucks["fuel_used_l"].mean()
    mean_bus = buses["fuel_used_l"].mean()
    truth = mean_truck > mean_bus
    expl = f"Avg truck fuel: {mean_truck:.2f} L; Avg bus fuel: {mean_bus:.2f} L."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The route with the greatest delay (29 minutes) occurred under rain weather."""
    max_delay = df["delay_minutes"].max()
    rows = df[df["delay_minutes"] == max_delay]
    truth = (normalize_str(rows["weather"]) == "rain").all()
    expl = f"Greatest delay: {max_delay} min; Weather(s): {', '.join(rows['weather'].unique())}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All routes with average speed above 60 kph have a delay of at least 6 minutes."""
    fast = df[df["avg_speed_kph"] > 60]
    viol = fast[fast["delay_minutes"] < 6]
    truth = viol.empty
    if truth:
        expl = f"All {len(fast)} fast routes have delay ≥ 6 minutes."
    else:
        expl = f"{len(viol)} fast routes have delay < 6 minutes (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No van route has fuel consumption above 45 liters."""
    vans = df[normalize_str(df["vehicle_type"]) == "van"]
    viol = vans[vans["fuel_used_l"] > 45]
    truth = viol.empty
    if truth:
        expl = "No van exceeds 45 L fuel consumption."
    else:
        expl = f"{len(viol)} van(s) exceed 45 L (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The total number of routes with cloudy weather equals the number of routes with clear weather."""
    cloudy_cnt = (normalize_str(df["weather"]) == "cloudy").sum()
    clear_cnt = (normalize_str(df["weather"]) == "clear").sum()
    truth = cloudy_cnt == clear_cnt
    expl = f"Cloudy routes: {cloudy_cnt}; Clear routes: {clear_cnt}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All trucks with fuel consumption above 40 liters have a delay of at least 10 minutes."""
    trucks = df[normalize_str(df["vehicle_type"]) == "truck"]
    high_fuel = trucks[trucks["fuel_used_l"] > 40]
    viol = high_fuel[high_fuel["delay_minutes"] < 10]
    truth = viol.empty
    if truth:
        expl = f"All {len(high_fuel)} high‑fuel trucks have delay ≥ 10 minutes."
    else:
        expl = f"{len(viol)} high‑fuel trucks have delay < 10 minutes (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The bus with the lowest fuel usage (7.5 liters) still experienced a delay longer than 20 minutes."""
    buses = df[normalize_str(df["vehicle_type"]) == "bus"]
    if buses.empty:
        return False, "No bus records."
    min_fuel = buses["fuel_used_l"].min()
    bus_min = buses[buses["fuel_used_l"] == min_fuel]
    truth = (bus_min["delay_minutes"] > 20).all()
    expl = f"Min bus fuel: {min_fuel} L; Corresponding delay(s): {', '.join(map(str, bus_min['delay_minutes'].tolist()))}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Every route that lists "cloudy" weather has a distance greater than 90 km."""
    cloudy = df[normalize_str(df["weather"]) == "cloudy"]
    viol = cloudy[cloudy["distance_km"] <= 90]
    truth = viol.empty
    if truth:
        expl = f"All {len(cloudy)} cloudy routes have distance > 90 km."
    else:
        expl = f"{len(viol)} cloudy routes have distance ≤ 90 km (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one van route where the average speed is below 50 kph."""
    vans = df[normalize_str(df["vehicle_type"]) == "van"]
    exists = (vans["avg_speed_kph"] < 50).any()
    truth = bool(exists)
    if truth:
        count = (vans["avg_speed_kph"] < 50).sum()
        expl = f"{count} van(s) have avg speed < 50 kph."
    else:
        expl = "No van has avg speed < 50 kph."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All routes with a delay of exactly 6 minutes are trucks."""
    six = df[df["delay_minutes"] == 6]
    viol = six[normalize_str(six["vehicle_type"]) != "truck"]
    truth = viol.empty
    if truth:
        expl = f"All {len(six)} routes with 6‑minute delay are trucks."
    else:
        expl = f"{len(viol)} routes with 6‑minute delay are not trucks (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The sum of delays for all bus routes exceeds 100 minutes."""
    buses = df[normalize_str(df["vehicle_type"]) == "bus"]
    total_delay = buses["delay_minutes"].sum()
    truth = total_delay > 100
    expl = f"Total bus delay: {total_delay} minutes."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_33.csv")
    # Convert numeric columns safely
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Ensure string columns are stripped
    df["vehicle_type"] = df["vehicle_type"].astype(str).str.strip()
    df["weather"] = df["weather"].astype(str).str.strip()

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
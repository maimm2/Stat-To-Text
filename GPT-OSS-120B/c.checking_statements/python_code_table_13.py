import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_strings(df: pd.DataFrame):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip().str.lower()
    return df

def stmt_1(df: pd.DataFrame):
    """1. All bus routes have an average speed between 46.5 and 64.4 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    cond = buses["avg_speed_kph"].between(46.5, 64.4, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(buses)} bus routes satisfy the speed range."
    else:
        viol = buses[~cond]
        expl = f"{len(viol)} bus routes violate (speeds: {', '.join(map(str, viol['avg_speed_kph'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All routes with clear weather have a delay of 27 minutes or less."""
    clear = df[df["weather"] == "clear"]
    cond = clear["delay_minutes"] <= 27
    truth = cond.all()
    if truth:
        expl = f"All {len(clear)} clear‑weather routes have delay ≤27."
    else:
        viol = clear[~cond]
        expl = f"{len(viol)} clear routes exceed 27 min (delays: {', '.join(map(str, viol['delay_minutes'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All trucks use less than 38 liters of fuel."""
    trucks = df[df["vehicle_type"] == "truck"]
    cond = trucks["fuel_used_l"] < 38
    truth = cond.all()
    if truth:
        expl = f"All {len(trucks)} trucks use <38 L."
    else:
        viol = trucks[~cond]
        expl = f"{len(viol)} trucks use ≥38 L (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All vans travel more than 140 km in distance."""
    vans = df[df["vehicle_type"] == "van"]
    cond = vans["distance_km"] > 140
    truth = cond.all()
    if truth:
        expl = f"All {len(vans)} vans travel >140 km."
    else:
        viol = vans[~cond]
        expl = f"{len(viol)} vans travel ≤140 km (distances: {', '.join(map(str, viol['distance_km'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All routes with a delay greater than 20 minutes have weather that is either clear or rain."""
    delayed = df[df["delay_minutes"] > 20]
    cond = delayed["weather"].isin(["clear", "rain"])
    truth = cond.all()
    if truth:
        expl = f"All {len(delayed)} delayed routes have weather clear or rain."
    else:
        viol = delayed[~cond]
        expl = f"{len(viol)} delayed routes have other weather (e.g., {', '.join(viol['weather'].unique())})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one bus with fuel consumption below 20 liters."""
    buses = df[df["vehicle_type"] == "bus"]
    truth = (buses["fuel_used_l"] < 20).any()
    if truth:
        example = buses[buses["fuel_used_l"] < 20].iloc[0]
        expl = f"Bus route {example['route_id']} uses {example['fuel_used_l']} L."
    else:
        expl = "No bus uses <20 L."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one truck with an average speed above 65 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    truth = (trucks["avg_speed_kph"] > 65).any()
    if truth:
        example = trucks[trucks["avg_speed_kph"] > 65].iloc[0]
        expl = f"Truck route {example['route_id']} averages {example['avg_speed_kph']} kph."
    else:
        expl = "No truck exceeds 65 kph."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one van with a delay exceeding 20 minutes."""
    vans = df[df["vehicle_type"] == "van"]
    truth = (vans["delay_minutes"] > 20).any()
    if truth:
        example = vans[vans["delay_minutes"] > 20].iloc[0]
        expl = f"Van route {example['route_id']} delayed {example['delay_minutes']} min."
    else:
        expl = "No van has delay >20 min."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one route with windy weather and an average speed below 50 kph."""
    windy = df[df["weather"] == "windy"]
    truth = (windy["avg_speed_kph"] < 50).any()
    if truth:
        example = windy[windy["avg_speed_kph"] < 50].iloc[0]
        expl = f"Route {example['route_id']} (windy) averages {example['avg_speed_kph']} kph."
    else:
        expl = "No windy route has speed <50 kph."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one bus with a distance under 110 km."""
    buses = df[df["vehicle_type"] == "bus"]
    truth = (buses["distance_km"] < 110).any()
    if truth:
        example = buses[buses["distance_km"] < 110].iloc[0]
        expl = f"Bus route {example['route_id']} distance {example['distance_km']} km."
    else:
        expl = "No bus travels <110 km."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most bus routes have an average speed above 50 kph."""
    buses = df[df["vehicle_type"] == "bus"]
    total = len(buses)
    above = (buses["avg_speed_kph"] > 50).sum()
    truth = above > total / 2
    expl = f"{above}/{total} bus routes exceed 50 kph."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most routes experience either cloudy or clear weather."""
    total = len(df)
    good = df["weather"].isin(["cloudy", "clear"]).sum()
    truth = good > total / 2
    expl = f"{good}/{total} routes are cloudy or clear."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most routes have a delay of less than 10 minutes."""
    total = len(df)
    good = (df["delay_minutes"] < 10).sum()
    truth = good > total / 2
    expl = f"{good}/{total} routes have delay <10 min."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No truck has a delay greater than 12 minutes."""
    trucks = df[df["vehicle_type"] == "truck"]
    truth = (trucks["delay_minutes"] > 12).sum() == 0
    if truth:
        expl = "All trucks have delay ≤12 min."
    else:
        viol = trucks[trucks["delay_minutes"] > 12]
        expl = f"{len(viol)} trucks exceed 12 min (max {viol['delay_minutes'].max()} min)."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No van has an average speed above 62 kph."""
    vans = df[df["vehicle_type"] == "van"]
    truth = (vans["avg_speed_kph"] > 62).sum() == 0
    if truth:
        expl = "All vans have speed ≤62 kph."
    else:
        viol = vans[vans["avg_speed_kph"] > 62]
        expl = f"{len(viol)} vans exceed 62 kph (max {viol['avg_speed_kph'].max()} kph)."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If the weather is rainy, then the vehicle type is bus or van."""
    rainy = df[df["weather"] == "rain"]
    truth = rainy["vehicle_type"].isin(["bus", "van"]).all()
    if truth:
        expl = f"All {len(rainy)} rainy routes are bus or van."
    else:
        viol = rainy[~rainy["vehicle_type"].isin(["bus", "van"])]
        expl = f"{len(viol)} rainy routes are other types (e.g., {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If the vehicle type is bus, then fuel used is at least 19.4 liters."""
    buses = df[df["vehicle_type"] == "bus"]
    truth = (buses["fuel_used_l"] >= 19.4).all()
    if truth:
        expl = f"All {len(buses)} buses use ≥19.4 L."
    else:
        viol = buses[buses["fuel_used_l"] < 19.4]
        expl = f"{len(viol)} buses use <19.4 L (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If the average speed is above 65 kph, then the vehicle type is truck."""
    fast = df[df["avg_speed_kph"] > 65]
    truth = fast["vehicle_type"].eq("truck").all()
    if truth:
        expl = f"All {len(fast)} fast routes are trucks."
    else:
        viol = fast[~fast["vehicle_type"].eq("truck")]
        expl = f"{len(viol)} fast routes are not trucks (types: {', '.join(viol['vehicle_type'].unique())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If the delay is exactly 27 minutes, then the weather is clear."""
    exact = df[df["delay_minutes"] == 27]
    truth = exact["weather"].eq("clear").all()
    if truth:
        expl = f"All {len(exact)} routes with 27 min delay are clear."
    else:
        viol = exact[~exact["weather"].eq("clear")]
        expl = f"{len(viol)} such routes have weather {', '.join(viol['weather'].unique())}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If the vehicle type is van, then fuel used is greater than 24 liters."""
    vans = df[df["vehicle_type"] == "van"]
    truth = (vans["fuel_used_l"] > 24).all()
    if truth:
        expl = f"All {len(vans)} vans use >24 L."
    else:
        viol = vans[vans["fuel_used_l"] <= 24]
        expl = f"{len(viol)} vans use ≤24 L (values: {', '.join(map(str, viol['fuel_used_l'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_13.csv")
    # Convert numeric columns
    numeric_cols = ["distance_km", "avg_speed_kph", "fuel_used_l", "delay_minutes"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = normalize_strings(df)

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
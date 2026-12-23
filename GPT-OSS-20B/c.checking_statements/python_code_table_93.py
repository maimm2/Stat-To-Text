import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All trucks have average speed less than 59 kph."""
    trucks = df[df["vehicle_type"] == "truck"]
    condition = trucks["avg_speed_kph"] < 59
    truth = condition.all()
    if truth:
        expl = f"All {len(trucks)} trucks have avg speed < 59 kph."
    else:
        viol = trucks[~condition]
        expl = f"{len(viol)} trucks violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All vans have distance greater than 90 km."""
    vans = df[df["vehicle_type"] == "van"]
    condition = vans["distance_km"] > 90
    truth = condition.all()
    if truth:
        expl = f"All {len(vans)} vans have distance > 90 km."
    else:
        viol = vans[~condition]
        expl = f"{len(viol)} vans violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All routes with rain weather have delay minutes greater than 5."""
    rain = df[df["weather"] == "rain"]
    condition = rain["delay_minutes"] > 5
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rain routes have delay > 5 minutes."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rain routes violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All routes with wind weather have average speed greater than 51 kph."""
    wind = df[df["weather"] == "wind"]
    condition = wind["avg_speed_kph"] > 51
    truth = condition.all()
    if truth:
        expl = f"All {len(wind)} wind routes have avg speed > 51 kph."
    else:
        viol = wind[~condition]
        expl = f"{len(viol)} wind routes violate the rule."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All routes with wind weather have fuel used less than 45 liters."""
    wind = df[df["weather"] == "wind"]
    condition = wind["fuel_used_l"] < 45
    truth = condition.all()
    if truth:
        expl = f"All {len(wind)} wind routes have fuel used < 45 liters."
    else:
        viol = wind[~condition]
        expl = f"{len(viol)} wind routes violate the rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All routes with clear weather have average speed greater than 48 kph."""
    clear = df[df["weather"] == "clear"]
    condition = clear["avg_speed_kph"] > 48
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes have avg speed > 48 kph."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate the rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All routes with clear weather have fuel used greater than 10 liters."""
    clear = df[df["weather"] == "clear"]
    condition = clear["fuel_used_l"] > 10
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes have fuel used > 10 liters."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All routes with clear weather have distance less than 210 km."""
    clear = df[df["weather"] == "clear"]
    condition = clear["distance_km"] < 210
    truth = condition.all()
    if truth:
        expl = f"All {len(clear)} clear routes have distance < 210 km."
    else:
        viol = clear[~condition]
        expl = f"{len(viol)} clear routes violate the rule."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All routes with rain weather have distance greater than 100 km."""
    rain = df[df["weather"] == "rain"]
    condition = rain["distance_km"] > 100
    truth = condition.all()
    if truth:
        expl = f"All {len(rain)} rain routes have distance > 100 km."
    else:
        viol = rain[~condition]
        expl = f"{len(viol)} rain routes violate the rule."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one route with delay minutes greater than 25."""
    condition = df["delay_minutes"] > 25
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} route(s) with delay > 25 minutes."
    else:
        expl = "No route found with delay > 25 minutes."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one route with fuel used less than 12 liters."""
    condition = df["fuel_used_l"] < 12
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} route(s) with fuel used < 12 liters."
    else:
        expl = "No route found with fuel used < 12 liters."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one route with average speed greater than 60 kph."""
    condition = df["avg_speed_kph"] > 60
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} route(s) with avg speed > 60 kph."
    else:
        expl = "No route found with avg speed > 60 kph."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one route with distance less than 120 km."""
    condition = df["distance_km"] < 120
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} route(s) with distance < 120 km."
    else:
        expl = "No route found with distance < 120 km."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one route with weather clear and delay minutes greater than 20."""
    condition = (df["weather"] == "clear") & (df["delay_minutes"] > 20)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} clear route(s) with delay > 20 minutes."
    else:
        expl = "No clear route found with delay > 20 minutes."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one route with weather clear and fuel used greater than 30 liters."""
    condition = (df["weather"] == "clear") & (df["fuel_used_l"] > 30)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} clear route(s) with fuel used > 30 liters."
    else:
        expl = "No clear route found with fuel used > 30 liters."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one route with weather rain and fuel used less than 25 liters."""
    condition = (df["weather"] == "rain") & (df["fuel_used_l"] < 25)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} rain route(s) with fuel used < 25 liters."
    else:
        expl = "No rain route found with fuel used < 25 liters."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one route with weather wind and average speed less than 52 kph."""
    condition = (df["weather"] == "wind") & (df["avg_speed_kph"] < 52)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} wind route(s) with avg speed < 52 kph."
    else:
        expl = "No wind route found with avg speed < 52 kph."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one route with vehicle type bus and delay minutes equal to 3."""
    condition = (df["vehicle_type"] == "bus") & (df["delay_minutes"] == 3)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} bus route(s) with delay = 3 minutes."
    else:
        expl = "No bus route found with delay = 3 minutes."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one route with vehicle type bus and delay minutes equal to 28."""
    condition = (df["vehicle_type"] == "bus") & (df["delay_minutes"] == 28)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} bus route(s) with delay = 28 minutes."
    else:
        expl = "No bus route found with delay = 28 minutes."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one route with vehicle type van and fuel used greater than 30 liters."""
    condition = (df["vehicle_type"] == "van") & (df["fuel_used_l"] > 30)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} van route(s) with fuel used > 30 liters."
    else:
        expl = "No van route found with fuel used > 30 liters."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_93.csv")

    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        except Exception:
            pass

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
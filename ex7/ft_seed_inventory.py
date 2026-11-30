def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    if unit == "packets":
        print(f"{seed_type} seeds: {quantity} {unit} availble")
    elif unit == "grams":
        print(f"{seed_type} seeds: {quantity} {unit} total")
    elif unit == "area":
        print(f"{seed_type} seeds: covers {quantity} square meters")

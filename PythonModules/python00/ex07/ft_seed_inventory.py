def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    x: str = "covers " if unit == "area" else ""
    if unit == "packets":
        y = "packets avalaible"
    elif unit == "area":
        y = "square meters"
    elif unit == "grams":
        y = "grams total"
    else:
        print("Unknown unit type")
        return
    print(f"{seed_type[:1].upper()}{seed_type[1:]} seeds: {x}{quantity} {y}")


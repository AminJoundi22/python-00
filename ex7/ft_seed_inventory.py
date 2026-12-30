def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    # Kanbdew b smit naw3 dyal zri3a b 7arf kbir.
    seed_name = seed_type.capitalize()

    # Kol unit 3andha tari9a mo3ayana f affichage.
    if unit == "packets":
        print(f"{seed_name} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{seed_name} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{seed_name} seeds: covers {quantity} square meters")
    else:
        # Ila unit ma m3rofach, kan'affichiw ghir had message.
        print("Unknown unit type")

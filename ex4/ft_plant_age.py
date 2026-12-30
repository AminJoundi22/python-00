def ft_plant_age():
    # Kan9raw 3mer nbat b ayam.
    age = int(input("Enter plant age in days: "))

    # Nbat kaywli wajed ghir ila fat 60 nhar, machi 60 b dabt.
    if age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")

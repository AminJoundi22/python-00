def ft_water_reminder():
    # Ch7al mn nhar daz mn akher mara s9ina nbatat?
    days = int(input("Days since last watering: "))

    # Ila fat jouj iyam, khasna ns9iw nbatat.
    if days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")

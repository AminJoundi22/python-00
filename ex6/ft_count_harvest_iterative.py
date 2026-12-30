def ft_count_harvest_iterative():
    # Kanakhdo ch7al ba9i mn nhar 7ta l7sad.
    days = int(input("Days until harvest: "))

    # Boucle for kat3awed mn nhar 1 7ta l3adad li 3tana l'utilisateur.
    for day in range(1, days + 1):
        print(f"Day {day}")

    # Mlli katsali l boucle, kan3lno belli ja waqt l7sad.
    print("Harvest time!")

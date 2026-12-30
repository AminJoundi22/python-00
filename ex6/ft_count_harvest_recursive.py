def ft_count_harvest_recursive():
    # Kanakhdo ch7al ba9i mn nhar 7ta l7sad.
    days = int(input("Days until harvest: "))

    # Fonction dakhlia kat3ayet l rasha bach t3dd nhar b nhar.
    def count_days(day):
        # Ila wslna l3adad, kan7bso recursion.
        if day > days:
            return

        print(f"Day {day}")
        count_days(day + 1)

    # Kanbdew l3ad mn nhar 1.
    count_days(1)

    # Message kayban mn b3d ma tkml l3ad.
    print("Harvest time!")

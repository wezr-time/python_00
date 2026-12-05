def count_recursively(start, max_days):
    if (start > max_days):
        return
    print(f"Day {start}")
    count_recursively(start + 1, max_days)


def ft_count_harvest_recursive():
    max_days = int(input("Days until harvest: "))
    count_recursively(1, max_days)
    print("Harvest time!")

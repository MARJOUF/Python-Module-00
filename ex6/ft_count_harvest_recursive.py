def ft_count_harvest_recursive():
    number = int(input("Days until harvest: "))
    ft_recursive(number)
    print("Harvest time!")


def ft_recursive(n: int):
    if 1 < n:
        ft_recursive(n - 1)
    print(f"Day {n}")

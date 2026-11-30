def ft_count_harvest_recursive():
    number=int(input("Days until harvest: "))
    ft_recursive(number)

def ft_recursive(n):
    if 1 < n:
        ft_recursive(n - 1)
    print(f"Day {n}")

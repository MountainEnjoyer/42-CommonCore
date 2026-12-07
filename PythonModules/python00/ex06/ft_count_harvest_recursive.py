def ft_count_harvest_recursive():
    val1 = int(input("Days until harvest: "))
    def rec(i, v):
        if i <= v:
            print(f"Day {i}")
            rec(i + 1, v)
    rec(1, val1)
    print("Harvest time!")


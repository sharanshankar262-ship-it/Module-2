from math import factorial

rows = int(input("Enter number of rows: "))
for n in range(rows):
    for space in range(rows - n + 1):
        print(" ", end="")
    for k in range(n + 1):
        val = factorial(n) // (factorial(k) * factorial(n - k))
        print(val, end=" ")
    print()

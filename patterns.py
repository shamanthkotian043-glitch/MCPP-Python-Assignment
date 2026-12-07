"""Print multiplication tables from 1 to 10 using nested loops."""

print("MULTIPLICATION TABLES (1 TO 10)")
print("-" * 91)

# The outer loop selects each number; the inner loop prints its table.
for number in range(1, 11):
    print(f"Table of {number}:")
    for multiplier in range(1, 11):
        print(f"{number:2} x {multiplier:2} = {number * multiplier:3}")
    print()

""" Q2. Nested-Loop Program """

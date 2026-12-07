"""Main program that imports and uses functions from mymath.py."""

import mymath

def main():
    while True:
        print("\n===== MYMATH MODULE MENU =====")
        print("1. Find factorial")
        print("2. Check whether a number is prime")
        print("3. Reverse a number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Program ended. Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select a number from 1 to 4.")
            continue

        try:
            number = int(input("Enter an integer: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if choice == "1":
            try:
                print("Factorial =", mymath.factorial(number))
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            if mymath.is_prime(number):
                print(number, "is a prime number.")
            else:
                print(number, "is not a prime number.")
        else:
            print("Reversed number =", mymath.reverse_number(number))

if __name__ == "__main__":
    main()

""" Q3. Program as a Module """

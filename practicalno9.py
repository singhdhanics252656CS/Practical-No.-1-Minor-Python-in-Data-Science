def squares_and_even_count():
    print("Squares of numbers from 1 to 10:")
    for i in range(1, 11):
        print(f"{i}^2 = {i**2}")

    print("\nEnter 5 numbers:")
    numbers = []
    for _ in range(5):
        try:
            num = int(input("Enter a number: "))
            numbers.append(num)
        except ValueError:
            print("Invalid input! Please enter an integer.")

    even_count = sum(1 for n in numbers if n % 2 == 0)
    print(f"\nYou entered: {numbers}")
    print(f"Number of even values: {even_count}")

squares_and_even_count()

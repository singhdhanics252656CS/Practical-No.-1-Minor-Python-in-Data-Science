import math

def compute_square_roots():
    print("Enter numbers:")
    numbers = input().split()
    
    print("\nResults:")
    for num in numbers:
        try:
            value = float(num)
            if value < 0:
                raise ValueError("Negative number")
            sqrt_val = math.sqrt(value)
            print(f"√{value} = {sqrt_val:.4f}")
        except ValueError:
            print(f"Invalid input: '{num}' (must be a non-negative number)")

compute_square_roots()

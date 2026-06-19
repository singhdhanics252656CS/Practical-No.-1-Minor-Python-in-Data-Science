import math

def triangle_area():
    print("Enter the three sides of the triangle:")
    try:
        a = float(input("Side a: "))
        b = float(input("Side b: "))
        c = float(input("Side c: "))

        if a + b > c and a + c > b and b + c > a:
            s = (a + b + c) / 2 
            area = math.sqrt(s * (s - a) * (s - b) * (s - c))
            print(f"\nThe area of the triangle is: {area:.2f}")
        else:
            print("\nInvalid triangle: The sum of any two sides must be greater than the third side.")
    except ValueError:
        print("\nInvalid input: Please enter numeric values.")

triangle_area()

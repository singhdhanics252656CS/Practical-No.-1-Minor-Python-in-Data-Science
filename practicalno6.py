def list_operations():
    numbers = [12, 45, 23, 67, 34, 89, 10, 56, 78, 90]
    print("Original list:", numbers)

    maximum = max(numbers)
    minimum = min(numbers)
    average = sum(numbers) / len(numbers)

    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
    print(f"Average: {average:.2f}")

    ascending = sorted(numbers)
    descending = sorted(numbers, reverse=True)

    print("Ascending order:", ascending)
    print("Descending order:", descending)

    numbers.append(100)
    print("After adding 100:", numbers)

    numbers.pop(0)
    print("After removing first item:", numbers)

list_operations()

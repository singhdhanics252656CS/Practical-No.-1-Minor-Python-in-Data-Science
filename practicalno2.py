def add_numbers():
    numbers = input("Enter numbers: ")
    
    num_list = [int(x) for x in numbers.split()]
    
    total = sum(num_list)

    print("The total is:", total)

add_numbers()

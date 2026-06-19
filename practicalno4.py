def swap_elements(lst, index1, index2):
    try:
        lst[index1], lst[index2] = lst[index2], lst[index1]
        print("Updated list:", lst)
    except IndexError:
        print("Invalid indices! Please provide valid positions.")

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

swap_elements(numbers, 1, 3)

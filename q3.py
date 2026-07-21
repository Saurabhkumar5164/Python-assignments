def second_largest(numbers):
    unique_numbers = list(set(numbers))

    if len(unique_numbers) < 2:
        return "Second largest number does not exist."

    unique_numbers.sort()

    return unique_numbers[-2]


numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Second Largest:", second_largest(numbers))
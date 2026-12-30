def find_max(numbers):
    if len(numbers) == 0:
        return None

    max_val = numbers[0]
    for num in numbers
        if num > max_val:
            max_val = num

    return max_val


nums = [12, 45, 7, 89, 23]
print("Maximum value is:", find_max(nums))

negative_nums = [-8, -3, -15]
print("Maximum value is:", find_max(negative_nums))

empty_nums = []
print("Maximum value is:", find_max(empty_nums))

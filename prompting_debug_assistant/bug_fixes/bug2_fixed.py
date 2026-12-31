def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty list")

    total = 0

    for number in numbers:
        total += number

    count = len(numbers)
    average = total / count

    return average


def main():
    values = []
    try:
        result = calculate_average(values)
        print("Average:", result)
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()

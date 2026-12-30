def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    count = len(numbers)
    average = total / count

    return average


def main():
    values = []
    result = calculate_average(values)
    print("Average:", result)


if __name__ == "__main__":
    main()

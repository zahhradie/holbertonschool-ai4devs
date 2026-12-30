def get_last_n_items(items, n):
    if n <= 0:
        return []

    result = []
    start_index = len(items) - n + 1

    for i in range(start_index, len(items)):
        result.append(items[i])

    return result

data = ["a", "b", "c", "d", "e"]
print("Last 3 items:", get_last_n_items(data, 3))
print("Last 5 items:", get_last_n_items(data, 5))

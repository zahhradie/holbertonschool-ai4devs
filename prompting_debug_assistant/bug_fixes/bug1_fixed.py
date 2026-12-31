def get_last_items(items, n):
    """Return the last n items from a list."""
    if n <= 0:
        return []

    start = len(items) - n
    return items[start:]


numbers = [10, 20, 30, 40, 50]
print(get_last_items(numbers, 3))

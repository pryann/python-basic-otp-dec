# Minimum kiválasztás


def get_minimum(values: list[int]) -> int:
    """A lista legkisebb elemét adja vissza."""
    if not values:
        raise ValueError("Üres listának nincs minimuma")

    min_value = values[0]
    for value in values[1:]:
        if value < min_value:
            min_value = value
    return min_value


val = [10, 20, 30, 40, 50]

print(get_minimum(val))
print(min(val))

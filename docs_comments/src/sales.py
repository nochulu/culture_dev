# TODO: refactor this module using business logic names

def _row(line):
    """Parses a CSV line into a sale record dictionary.

    Args:
        line: CSV string in format ``name,category,price,quantity``

    Returns:
        dict with keys: n (name), c (category), a (amount), q (quantity)
    """
    parts = line.strip().split(",")
    name = parts[0]
    category = parts[1]
    amount = float(parts[2])
    quantity = int(float(parts[3]))
    return {"n": name, "c": category, "a": amount, "q": quantity}


def total(data, discount=0):
    """Calculates total sales amount with optional discount.

    Args:
        data: list of sale record dicts
        discount: discount percentage (0-100)

    Returns:
        float total after discount
    """
    s = sum(x["a"] * x["q"] for x in data)
    if discount:
        s = s * (1 - discount / 100)
    return round(s, 2)


def find_big(data, threshold):
    """Returns records where total value exceeds threshold.

    Args:
        data: list of sale record dicts
        threshold: minimum value

    Returns:
        filtered list
    """
    return [x for x in data if x["a"] * x["q"] > threshold]


def by_category(data, category):
    """Filters records by category.

    Args:
        data: list of sale record dicts
        category: category string

    Returns:
        filtered list
    """
    return [x for x in data if x["c"] == category]

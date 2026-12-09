"""Our own min, max and mean, written with loops instead of Python's built-ins.

Each uses the accumulator pattern: a variable holds the answer so far and
is updated as the loop looks at each value in turn.
"""


def get_values(records, field):
    """Return a list of one column's values, e.g. every delivery_cost."""
    values = []
    for record in records:
        values.append(record[field])
    return values


def find_min(values):
    """Return the smallest value in the list."""
    # An empty list has no minimum, so raise a clear error instead of
    # crashing later on values[0].
    if len(values) == 0:
        raise ValueError("list is empty")

    # Start from the first value, not 0, or 0 would always "win".
    smallest = values[0]
    for value in values:
        if value < smallest:
            smallest = value
    return smallest


def find_max(values):
    """Return the largest value in the list."""
    if len(values) == 0:
        raise ValueError("list is empty")

    # Start from the first value, so negative numbers still work.
    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest


def calculate_mean(values):
    """Return the mean (average): the total divided by how many values."""
    # Checking for an empty list avoids dividing by zero.
    if len(values) == 0:
        raise ValueError("list is empty")

    # Two accumulators: a running total and a running count.
    total = 0
    count = 0
    for value in values:
        total = total + value
        count = count + 1
    return total / count

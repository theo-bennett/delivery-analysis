"""
Our own versions of minimum, maximum and average (mean).

Python has built-in min(), max() and sum(), but here we write the
algorithms ourselves with loops so we can see how they work.

All three use the "accumulator" pattern: keep one variable (the
accumulator) that holds the answer so far, look at each value in turn,
and update the accumulator when needed. When the loop ends, the
accumulator holds the final answer.
"""


def get_values(records, field):
    """Return a list of one column's values, e.g. every delivery_cost."""
    values = []
    for record in records:
        values.append(record[field])
    return values


def find_min(values):
    """Return the smallest value in the list."""
    # An empty list has no smallest value, so we stop with a clear error
    # instead of returning a wrong answer.
    if len(values) == 0:
        raise ValueError("list is empty")

    # Start with the first value, not 0. If we started at 0, a list of
    # costs like [9.31, 8.75] would wrongly report 0 as the minimum.
    smallest = values[0]

    # Compare every value with the smallest one seen so far.
    for value in values:
        if value < smallest:
            smallest = value
    return smallest


def find_max(values):
    """Return the largest value in the list."""
    if len(values) == 0:
        raise ValueError("list is empty")

    # Start with the first value, not 0, so negative numbers
    # (like longitudes) still give the right answer.
    largest = values[0]

    for value in values:
        if value > largest:
            largest = value
    return largest


def calculate_mean(values):
    """Return the mean (average): the total divided by how many values."""
    if len(values) == 0:
        # Without this check we would divide by zero.
        raise ValueError("list is empty")

    # Here the accumulators are a running total and a running count.
    total = 0
    count = 0
    for value in values:
        total = total + value
        count = count + 1
    return total / count

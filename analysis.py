"""
Analysis helpers shared by both user interfaces:
  - main.py (the menu in the terminal)
  - app.py  (the Streamlit web page)

Keeping them here means the logic is written once and both interfaces
give the same answers.
"""

from algorithms import get_values

# The columns that hold numbers, so it makes sense to find their
# min, max and mean. Both interfaces show this list to the user.
NUMERIC_FIELDS = [
    "parcel_weight_kg",
    "distance_km",
    "estimated_minutes",
    "actual_minutes",
    "attempts",
    "delivery_cost",
]


def count_by(records, field):
    """Count how many records have each value of a field.

    Example: count_by(records, "status") might give
    {"Delivered": 573, "Failed": 157, ...}
    """
    counts = {}
    for record in records:
        key = record[field]
        # .get(key, 0) gives the count so far, or 0 the first time we
        # see this value. Then we add 1 for this record.
        counts[key] = counts.get(key, 0) + 1
    return counts


def count_unique(records, field):
    """Count how many different values a field has (e.g. how many depots)."""
    # Each different value becomes one key in the dictionary,
    # so the number of keys is the number of different values.
    return len(count_by(records, field))


def values_for_stats(records, field):
    """Return the values to use for statistics on a field.

    Cancelled deliveries never happened, so their actual_minutes is 0.
    Including those zeros would wrongly pull the average down, so for
    actual_minutes we leave cancelled deliveries out.
    """
    if field == "actual_minutes":
        kept = []
        for record in records:
            if record["status"] != "Cancelled":
                kept.append(record)
        return get_values(kept, field)
    return get_values(records, field)

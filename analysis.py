"""Counting helpers shared by the terminal menu (main.py) and the web page (app.py)."""

from algorithms import get_values

NUMERIC_FIELDS = [
    "parcel_weight_kg",
    "distance_km",
    "estimated_minutes",
    "actual_minutes",
    "attempts",
    "delivery_cost",
]


def count_by(records, field):
    """Count how many records have each value of a field, e.g. each status."""
    counts = {}
    for record in records:
        key = record[field]
        # .get(key, 0) gives 0 the first time we see this value.
        counts[key] = counts.get(key, 0) + 1
    return counts


def count_unique(records, field):
    """Count how many different values a field has (e.g. how many depots)."""
    return len(count_by(records, field))


def values_for_stats(records, field):
    """Return the values to use for statistics on a field."""
    # Cancelled deliveries have 0 actual minutes, which would wrongly
    # pull the average down, so leave them out for that field.
    if field == "actual_minutes":
        kept = []
        for record in records:
            if record["status"] != "Cancelled":
                kept.append(record)
        return get_values(kept, field)
    return get_values(records, field)

"""
Delivery Analysis App

This program reads a file of parcel deliveries (deliveries.csv) and
lets the user explore the data, for example the cheapest, most
expensive and average delivery cost.

Each line of the CSV file is one delivery. The first line is the
header, which names the columns (delivery_id, date, depot_id, ...).
"""

# The csv module is part of Python. It knows how to read CSV files
# properly, so we don't have to split each line on commas ourselves.
import csv

# Our own min, max and mean functions, written in algorithms.py.
from algorithms import get_values, find_min, find_max, calculate_mean

# The name of the data file. Writing it once at the top means we only
# have to change it in one place if the file is ever renamed.
DATA_FILE = "deliveries.csv"


def load_deliveries(filename):
    """Read the CSV and return a list of dictionaries, one per delivery."""
    records = []

    # "with open(...)" opens the file and closes it again automatically
    # when the block finishes, even if something goes wrong.
    # newline="" is what the csv module recommends when opening files.
    with open(filename, newline="") as file:

        # DictReader uses the header line as the keys. Each row comes
        # back as a dictionary, e.g. row["delivery_cost"] -> "9.31",
        # so we can look values up by column name instead of position.
        reader = csv.DictReader(file)

        for row in reader:
            # Everything read from a text file is a string (text).
            # "9.31" can't be added or compared as a number, so we
            # convert the number columns:
            #   float() for numbers with decimals (weights, costs...)
            #   int()   for whole numbers (minutes, attempts)
            row["latitude"] = float(row["latitude"])
            row["longitude"] = float(row["longitude"])
            row["parcel_weight_kg"] = float(row["parcel_weight_kg"])
            row["distance_km"] = float(row["distance_km"])
            row["delivery_cost"] = float(row["delivery_cost"])
            row["estimated_minutes"] = int(row["estimated_minutes"])
            row["actual_minutes"] = int(row["actual_minutes"])
            row["attempts"] = int(row["attempts"])

            # Add this delivery to our list. At the end, records is a
            # list of dictionaries: records[0] is the first delivery.
            records.append(row)

    return records


def count_records(records):
    """Count the records with a loop."""
    # Python's built-in len(records) would do this in one step. We use a
    # loop instead to show the counting algorithm: start at 0 and add 1
    # for every item we pass.
    count = 0
    for record in records:
        count = count + 1
    return count


def main():
    """Load the data and show a quick check that it worked."""
    records = load_deliveries(DATA_FILE)
    print("Loaded", count_records(records), "records")
    print("First record:", records[0])

    # Try out our own algorithms on the delivery costs.
    costs = get_values(records, "delivery_cost")
    print("Cheapest delivery:", find_min(costs))
    print("Most expensive delivery:", find_max(costs))
    print("Average cost:", round(calculate_mean(costs), 2))


# This line is true only when you run this file directly
# (python3 main.py). If another file imports main.py, main() is not run
# automatically, so its functions can be reused or tested on their own.
if __name__ == "__main__":
    main()

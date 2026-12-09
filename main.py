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

# The os module helps us build file paths that work on any computer.
import os

# Our own min, max and mean functions, written in algorithms.py.
from algorithms import get_values, find_min, find_max, calculate_mean

# Shared counting helpers, also used by the web page (app.py).
from analysis import NUMERIC_FIELDS, count_by, count_unique, values_for_stats

# Functions that keep asking until the user types something valid.
from input_helpers import ask_menu_choice, ask_int

# The full path of the data file. __file__ is the path of this script,
# so the data file is found next to it even if you run the program
# from a different folder.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "deliveries.csv")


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


def show_summary(records):
    """Menu option 1: print an overview of the whole dataset."""
    print("\n--- Dataset summary ---")
    print("Records loaded:", count_records(records))

    # Dates are stored as text like "2026-09-17". Because the format is
    # year-month-day, comparing the text puts them in date order, so our
    # find_min/find_max give the first and last dates.
    dates = get_values(records, "date")
    print("Date range:", find_min(dates), "to", find_max(dates))

    print("Depots:", count_unique(records, "depot_id"))
    print("Drivers:", count_unique(records, "driver_id"))

    print("Deliveries by status:")
    status_counts = count_by(records, "status")
    for status in status_counts:
        print("  ", status, ":", status_counts[status])


def show_statistics(records):
    """Menu option 2: min, max and mean for a numeric field the user picks."""
    print("\n--- Statistics ---")

    # Show the fields as a numbered list (starting at 1 for the user).
    for i in range(len(NUMERIC_FIELDS)):
        print(" ", i + 1, "-", NUMERIC_FIELDS[i])
    number = ask_int("Choose a field (1-" + str(len(NUMERIC_FIELDS)) + "): ",
                     1, len(NUMERIC_FIELDS))

    # Turn the user's number back into a list position (lists start at 0).
    field = NUMERIC_FIELDS[number - 1]
    values = values_for_stats(records, field)

    print("\nStatistics for", field)
    if field == "actual_minutes":
        print("(Cancelled deliveries are left out: their actual time is 0)")
    print("  Minimum:", round(find_min(values), 2))
    print("  Maximum:", round(find_max(values), 2))
    print("  Mean:   ", round(calculate_mean(values), 2))


def main():
    """Load the data, then show the menu until the user chooses Exit."""
    # If the data file is missing, open() raises FileNotFoundError.
    # We catch it and show a friendly message instead of a crash.
    try:
        records = load_deliveries(DATA_FILE)
    except FileNotFoundError:
        print("Could not find the data file:", DATA_FILE)
        return

    print("Welcome to the Delivery Analysis App")

    # The menu loop: keep showing the menu until the user picks 0.
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Dataset summary")
        print("2. Statistics for a numeric field")
        # Later pieces (filter, search, sort, reports...) will be added here.
        print("0. Exit")

        choice = ask_menu_choice("Enter your choice: ", ["1", "2", "0"])

        # Call one function per menu option.
        if choice == "1":
            show_summary(records)
        elif choice == "2":
            show_statistics(records)
        elif choice == "0":
            print("Goodbye")
            break

        # Pause so the user can read the result before the menu returns.
        input("\nPress Enter to return to the menu...")


# This line is true only when you run this file directly
# (python3 main.py). If another file imports main.py, main() is not run
# automatically, so its functions can be reused or tested on their own.
if __name__ == "__main__":
    # Ctrl+C (KeyboardInterrupt) or the input ending (EOFError) would
    # normally show a long error message. We catch them and exit tidily.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")

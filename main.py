"""Delivery Analysis App: loads deliveries.csv and shows a menu in the terminal."""

import csv
import os 
# bring in Python's built-in tools for reading CSV files and finding files

from algorithms import get_values, find_min, find_max, calculate_mean
from analysis import NUMERIC_FIELDS, count_by, count_unique, values_for_stats
from input_helpers import ask_menu_choice, ask_int

# Finds the CSV next to this file, so the program works from any folder.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "deliveries.csv")


def load_deliveries(filename):
    """Load the delivery data from the CSV file.

    Opens the file, reads each row as a dictionary, converts the number
    columns from text to float/int so we can do maths with them, and adds
    each delivery to a list. Returns that list (1,000 deliveries).
    """
    records = []
    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["latitude"] = float(row["latitude"])
            row["longitude"] = float(row["longitude"])
            row["parcel_weight_kg"] = float(row["parcel_weight_kg"])
            row["distance_km"] = float(row["distance_km"])
            row["delivery_cost"] = float(row["delivery_cost"])
            row["estimated_minutes"] = int(row["estimated_minutes"])
            row["actual_minutes"] = int(row["actual_minutes"])
            row["attempts"] = int(row["attempts"])
            records.append(row)
    return records


def count_records(records):
    """Count the records with a loop."""
    count = 0
    for record in records:
        count = count + 1
    return count


def show_summary(records):
    """Menu option 1: print an overview of the whole dataset."""
    print("\n--- Dataset summary ---")
    print("Records loaded:", count_records(records))

    # Dates are YYYY-MM-DD text, which sorts in date order,
    # so min/max give the first and last dates.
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
    for i in range(len(NUMERIC_FIELDS)):
        print(" ", i + 1, "-", NUMERIC_FIELDS[i])
    number = ask_int("Choose a field (1-" + str(len(NUMERIC_FIELDS)) + "): ",
                     1, len(NUMERIC_FIELDS))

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
    try:
        records = load_deliveries(DATA_FILE)
    except FileNotFoundError:
        print("Could not find the data file:", DATA_FILE)
        return

    print("Welcome to the Delivery Analysis App")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Dataset summary")
        print("2. Statistics for a numeric field")
        print("0. Exit")

        choice = ask_menu_choice("Enter your choice: ", ["1", "2", "0"])

        if choice == "1":
            show_summary(records)
        elif choice == "2":
            show_statistics(records)
        elif choice == "0":
            print("Goodbye")
            break

        input("\nPress Enter to return to the menu...")


# Only runs when you start this file directly, not when app.py imports it.
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")

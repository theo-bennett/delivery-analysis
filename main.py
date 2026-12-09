import csv

DATA_FILE = "deliveries.csv"


def load_deliveries(filename):
    """Read the CSV and return a list of dictionaries, one per delivery."""
    records = []
    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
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


def main():
    records = load_deliveries(DATA_FILE)
    print("Loaded", count_records(records), "records")
    print("First record:", records[0])


if __name__ == "__main__":
    main()

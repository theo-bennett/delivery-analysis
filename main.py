with open("deliveries.csv") as file:
    header = file.readline()   # read the header so it isn't counted
    count = 0
    for line in file:
        count += 1
    print("Loaded", count, "records")

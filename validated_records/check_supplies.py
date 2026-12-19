import csv
import json

#Create variables
valid_records = []
rejected = 0
total_units = 0

# Read and validate CSV records
try:
    with open("data/supplies.csv","r",newline="",encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Convert units to integer
            # The value "five" cannot be converted to an integer,
            # so int() raises a ValueError.
            # Exception handling catches this error and rejects the record.
            # However, -2 can be converted to an integer,
            # so we use an if statement to check whether it is negative.
            try:
                units = int(row["units"])

            except ValueError:
                rejected += 1
                continue

            # Reject negative quantities
            # Zero is a valid quantity because the rule only rejects
            # negative numbers.
            # The int() function also converts the value into an integer,
            # so zero is stored as 0, not as the string "0".
            if units < 0:
                rejected += 1
                continue

            # Keep valid records
            valid_records.append({
                "item": row["item"],
                "units": units
            })

            # Calculate total units
            total_units += units

except FileNotFoundError:
    print("Input file missing.")

else:
    # Step 3: Save verified records
    # We save the output only after successfully reading the input.
    # This protects the previous JSON file if the input file is missing
    # and prevents the previous successful results from being overwritten.
    with open("reports/verified_supplies.json","w",encoding="utf-8") as file:
        json.dump(valid_records, file, indent=4)

    # Step 4: Print summary
    print("SUPPLY CHECK")
    print(f"Accepted: {len(valid_records)}")
    print(f"Rejected: {rejected}")
    print(f"Units: {total_units}")
    print("Saved: reports/verified_supplies.json")
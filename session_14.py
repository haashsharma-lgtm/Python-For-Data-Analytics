
# Session 14: File Handling (Text, CSV, JSON)

import csv
import json
from pathlib import Path

# Task 1: Create and Append UPI Text File

transactions = [
    ["TXN001", "01/12/2026", "Rahul", 1500, "SUCCESS"],
    ["TXN002", "02/12/2026", "Amit", 2500, "SUCCESS"],
    ["TXN003", "03/12/2026", "Priya", 1200, "FAILED"],
    ["TXN004", "04/12/2026", "Neha", 3000, "SUCCESS"],
    ["TXN005", "05/12/2026", "Karan", 1800, "SUCCESS"],
    ["TXN006", "06/12/2026", "Riya", 2200, "FAILED"],
    ["TXN007", "07/12/2026", "Jay", 3500, "SUCCESS"],
    ["TXN008", "08/12/2026", "Meera", 4000, "SUCCESS"],
    ["TXN009", "09/12/2026", "Vikas", 1700, "SUCCESS"],
    ["TXN010", "10/12/2026", "Pooja", 2800, "FAILED"],
    ["TXN011", "11/12/2026", "Rahul", 2000, "SUCCESS"],
    ["TXN012", "12/12/2026", "Amit", 3200, "SUCCESS"]
]

# Write first 10 transactions
with open("upi_log.txt", "w", encoding="utf-8") as file:
    for transaction in transactions[:10]:
        line = ",".join(map(str, transaction))
        file.write(line + "\n")

print("First 10 transactions written successfully.")

# Append remaining 2 transactions
with open("upi_log.txt", "a", encoding="utf-8") as file:
    for transaction in transactions[10:]:
        line = ",".join(map(str, transaction))
        file.write(line + "\n")

print("2 more transactions appended successfully.")

# Read text file
with open("upi_log.txt", "r", encoding="utf-8") as file:
    log_data = file.readlines()

print("Total Transaction Lines:", len(log_data))
print()


# Task 2: Create and Read CSV File

with open("upi_payments.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "txn_id",
        "date",
        "payee",
        "amount_inr",
        "status"
    ])

    writer.writerows(transactions)

print("CSV file created successfully.")

# Read CSV using DictReader
success_total = 0

with open("upi_payments.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["status"] == "SUCCESS":
            success_total += float(row["amount_inr"])

print("Total SUCCESS Payments:", success_total)
print()


# Task 3: Create and Read JSON File

payee_summary = {}

# Initialize each payee
for transaction in transactions:
    payee = transaction[2]
    payee_summary[payee] = 0.0

# Calculate SUCCESS payments for each payee
for transaction in transactions:
    payee = transaction[2]
    amount = transaction[3]
    status = transaction[4]

    if status == "SUCCESS":
        payee_summary[payee] += amount

# Save dictionary into JSON file
with open("payee_summary.json", "w", encoding="utf-8") as file:
    json.dump(payee_summary, file, indent=2)

print("JSON file created successfully.")

# Load JSON file
with open("payee_summary.json", "r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print("Payee Summary:", loaded_data)

# Find payee with highest total
highest_payee = max(loaded_data, key=loaded_data.get)

print("Highest Paying Payee:", highest_payee)
print("Highest Total:", loaded_data[highest_payee])
print()


# Task 4: Create Folder and Manage Files

output_folder = Path("upi_output")

# Create output folder
output_folder.mkdir(exist_ok=True)

print("Output Folder Created:", output_folder.exists())

# Move files by re-saving them into output folder
file_names = [
    "upi_log.txt",
    "upi_payments.csv",
    "payee_summary.json"
]

for file_name in file_names:
    source_file = Path(file_name)
    destination_file = output_folder / file_name

    content = source_file.read_text(encoding="utf-8")

    destination_file.write_text(
        content,
        encoding="utf-8"
    )

    source_file.unlink()

    print(file_name, "moved successfully.")

print()

# Check whether files exist and print file sizes
for file_name in file_names:
    file_path = output_folder / file_name

    print(
        file_name,
        "Exists:", file_path.exists(),
        "Size:", file_path.stat().st_size, "bytes"
    )

print()

# List all CSV files using glob()
csv_files = list(output_folder.glob("*.csv"))

print("CSV Files:")

for csv_file in csv_files:
    print(csv_file.name)

print("\nSession 14 Completed Successfully!")

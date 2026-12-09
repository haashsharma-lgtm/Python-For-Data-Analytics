
# Session 15: Error and Exception Handling

import csv


# Task 1: Safe Amount Function

def safe_amount(text):
    try:
        return float(text)
    except ValueError:
        return None


amounts = ["250", "1,200", "abc", "", "75.5"]

print("Task 1: Safe Amount Results")

for amount in amounts:
    result = safe_amount(amount)
    print(amount, ":", result)

print()


# Task 2: File Handling with Exceptions

def read_payment_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

    except FileNotFoundError:
        print("Error: File not found. Please check the file name.")

    else:
        print("File opened successfully.")
        print("Total Rows:", len(rows))

    finally:
        print("File check done.")


print("Task 2: File Handling")

read_payment_file("upi_output/upi_payments.csv")

print()

# Test with misspelled file name
read_payment_file("upi_output/upi_paymnts.csv")

print()


# Task 3: Custom Exception for UPI ID

class InvalidUpiId(Exception):
    pass


def validate_upi_id(upi_id):

    if not upi_id or upi_id.count("@") != 1:
        raise InvalidUpiId("Invalid UPI ID")

    return "VALID"


upi_ids = [
    "chaishop@upi",
    "rahul@okaxis",
    "invalidupi",
    "two@@upi",
    ""
]

print("Task 3: UPI ID Validation")

for upi_id in upi_ids:
    try:
        result = validate_upi_id(upi_id)
        print(upi_id, ":", result)

    except InvalidUpiId as e:
        print(upi_id, ":", e)

print()


# Task 4: Success Rate and Payment Processing

def success_rate(success, total):
    try:
        rate = (success / total) * 100
        return round(rate, 2)

    except ZeroDivisionError:
        return 0


def process_payments(rows):

    good_rows = 0
    bad_rows = 0
    success_count = 0
    bad_records = []

    for row in rows:
        try:
            if not row["txn_id"]:
                raise ValueError("Missing transaction ID")

            amount = float(row["amount"])

            if amount <= 0:
                raise ValueError("Invalid payment amount")

            if row["status"] not in ["SUCCESS", "FAILED"]:
                raise ValueError("Invalid payment status")

            good_rows += 1

            if row["status"] == "SUCCESS":
                success_count += 1

        except (ValueError, KeyError) as e:
            bad_rows += 1
            bad_records.append(str(row) + " - " + str(e))

    # Write bad rows into text file
    with open("bad_rows.txt", "w", encoding="utf-8") as file:
        for record in bad_records:
            file.write(record + "\n")

    total_rows = len(rows)

    rate = success_rate(success_count, good_rows)

    print("Total Payment Rows:", total_rows)
    print("Good Rows:", good_rows)
    print("Bad Rows:", bad_rows)
    print("Successful Payments:", success_count)
    print("Success Rate:", rate, "%")
    print("Bad Rows saved in bad_rows.txt")


payment_rows = [
    {"txn_id": "TXN001", "amount": "1500", "status": "SUCCESS"},
    {"txn_id": "TXN002", "amount": "2000", "status": "SUCCESS"},
    {"txn_id": "TXN003", "amount": "abc", "status": "FAILED"},
    {"txn_id": "TXN004", "amount": "2500", "status": "SUCCESS"},
    {"txn_id": "TXN005", "amount": "1800", "status": "FAILED"},
    {"txn_id": "TXN006", "amount": "3000", "status": "SUCCESS"},
    {"txn_id": "TXN007", "amount": "-500", "status": "SUCCESS"},
    {"txn_id": "TXN008", "amount": "1200", "status": "SUCCESS"},
    {"txn_id": "", "amount": "2200", "status": "FAILED"},
    {"txn_id": "TXN010", "amount": "3500", "status": "SUCCESS"}
]

print("Task 4: Payment Processing")

process_payments(payment_rows)

print()

# Test ZeroDivisionError handling
print("Zero Division Test:", success_rate(0, 0))

print("\nSession 15 Completed Successfully!")

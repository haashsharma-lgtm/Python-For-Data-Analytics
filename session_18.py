
import re
import json
from pathlib import Path


# Task 1: Create Fest Messages File

messages = [
    "Rahul registered with rahul@gmail.com, Phone: 9876543210, Date: 14/02/2026, Ticket: Rs 250",
    "Amit registered with amit123@example.com, Phone: 8765432109, Date: 15/02/2026, Ticket: Rs 300",
    "Priya registered with priya.shah@yahoo.com, Phone: 7654321098, Date: 16/02/2026, Ticket: Rs 200",
    "Neha registered with neha@gmail.com, Phone: 9876501234, Date: 17/02/2026, Ticket: Rs 250",
    "Karan registered with karan.patel@outlook.com, Phone: 8765401234, Date: 18/02/2026, Ticket: Rs 350",
    "Riya registered with riya@gmail.com, Phone: 7654301234, Date: 19/02/2026, Ticket: Rs 250",
    "Jay registered with jay123@yahoo.com, Phone: 9876512345, Date: 20/02/2026, Ticket: Rs 300",
    "Meera registered with meera@gmail.com, Phone: 8765412345, Date: 21/02/2026, Ticket: Rs 200",
    "Vijay registered with vijay.shah@example.com, Phone: 7654312345, Date: 22/02/2026, Ticket: Rs 250",
    "Krishna registered with krishna@gmail.com, Phone: 9876523456, Date: 23/02/2026, Ticket: Rs 400",
    "Pooja registered with pooja@yahoo.com, Phone: 8765423456, Date: 24/02/2026, Ticket: Rs 300",
    "Aarav registered with aarav@gmail.com, Phone: 7654323456, Date: 25/02/2026, Ticket: Rs 250",
    "Mohan registered with mohan.example.com, Phone: 9876534567, Date: 26/02/2026, Ticket: Rs 200",
    "Sohan registered with sohan@.com, Phone: 8765434567, Date: 27/02/2026, Ticket: Rs 250",
    "Rohan registered with rohan@example, Phone: 7654334567, Date: 28/02/2026, Ticket: Rs 300"
]

input_file = Path("fest_messages.txt")

with open(input_file, "w", encoding="utf-8") as file:
    file.write("\n".join(messages))


# Task 1: Extract Valid Emails

print("Task 1: Valid Email Addresses")

with open(input_file, "r", encoding="utf-8") as file:
    text = file.read()

email_pattern = r'[\w.+-]+@[\w-]+\.[\w.-]+'

emails = re.findall(email_pattern, text)

print("Valid Emails:")

for email in emails:
    print(email)

print("Total Valid Emails:", len(emails))
print()


# Task 2: Extract Phone Numbers and Dates

print("Task 2: Phone Numbers and Dates")

phone_pattern = r'\b[6-9]\d{9}\b'

phone_numbers = re.findall(phone_pattern, text)

print("Phone Numbers:", phone_numbers)
print("Total Phone Numbers:", len(phone_numbers))

date_pattern = r'\d{2}/\d{2}/\d{4}'

date_match = re.search(date_pattern, text)

if date_match:
    first_date = date_match.group()
    line_number = text[:date_match.start()].count("\n") + 1

    print("First Matching Date:", first_date)
    print("Date Line Number:", line_number)

print()


# Task 3: Mask Phone Numbers

print("Task 3: Mask Phone Numbers")

masked_text = re.sub(
    r'\b[6-9]\d{5}(\d{4})\b',
    r'XXXXXX\1',
    text
)

masked_file = Path("fest_messages_masked.txt")

with open(masked_file, "w", encoding="utf-8") as file:
    file.write(masked_text)

print("Masked Phone Numbers:")

for line in masked_text.splitlines():
    print(line)

print("Masked File Saved Successfully")
print()


# Task 4: Calculate Ticket Revenue

print("Task 4: Ticket Revenue")

amount_pattern = r'Rs\s?(\d+)'

amounts = re.findall(amount_pattern, text)

ticket_revenue = [int(amount) for amount in amounts]

total_revenue = sum(ticket_revenue)

print("Ticket Amounts:", ticket_revenue)
print("Total Ticket Count:", len(ticket_revenue))
print("Total Ticket Revenue: Rs.", total_revenue)


# Save Summary in JSON File

summary = {
    "total_emails": len(emails),
    "total_phone_numbers": len(phone_numbers),
    "total_ticket_count": len(ticket_revenue),
    "total_revenue": total_revenue
}

summary_file = Path("fest_summary.json")

with open(summary_file, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

print()
print("Summary Saved Successfully")
print(summary)

print("\nSession 18 Completed Successfully!")

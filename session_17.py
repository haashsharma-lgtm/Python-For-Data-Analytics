
# Session 17: Modules and Packages

import statistics
import math
import datetime
from pathlib import Path


# Task 1: Custom Module Functions

def price_per_gb(price_inr, data_gb):
    return round(price_inr / data_gb, 2)


def validity_label(days):
    if 28 <= days <= 31:
        return "Monthly"
    elif 84 <= days <= 90:
        return "Quarterly"
    else:
        return "Other"


plans = [
    {"name": "Basic", "price": 199, "data": 2, "days": 28},
    {"name": "Smart", "price": 299, "data": 3, "days": 30},
    {"name": "Premium", "price": 599, "data": 2, "days": 84},
    {"name": "Family", "price": 799, "data": 3, "days": 90},
    {"name": "Annual", "price": 1999, "data": 2, "days": 365}
]

print("Task 1: Recharge Plans")

for plan in plans:
    cost = price_per_gb(plan["price"], plan["data"])
    label = validity_label(plan["days"])

    print("Plan:", plan["name"])
    print("Price per GB: Rs.", cost)
    print("Validity:", label)
    print()


# Task 2: Statistics Module

print("Task 2: Monthly Data Usage Analysis")

monthly_usage = [45, 52, 38, 60, 48, 55, 42, 50]

mean_usage = statistics.mean(monthly_usage)
median_usage = statistics.median(monthly_usage)
std_usage = statistics.stdev(monthly_usage)

print("Monthly Data Usage:", monthly_usage)
print("Mean Usage:", round(mean_usage, 2), "GB")
print("Median Usage:", round(median_usage, 2), "GB")
print("Standard Deviation:", round(std_usage, 2), "GB")

recharges_needed = math.ceil(100 / 28)

print("28-Day Recharges Needed for 100 Days:", recharges_needed)
print()


# Task 3: Date and Expiry Date Calculation

print("Task 3: Recharge Expiry Dates")

recharge_date = datetime.datetime.strptime(
    "05/11/2025", "%d/%m/%Y"
)

output_folder = Path("recharge_out")
output_folder.mkdir(exist_ok=True)

expiry_dates = []

for plan in plans:
    validity = plan["days"]

    expiry_date = recharge_date + datetime.timedelta(
        days=validity
    )

    formatted_date = expiry_date.strftime("%d/%m/%Y")

    result = (
        f"{plan['name']} - "
        f"{validity} Days - "
        f"Expiry Date: {formatted_date}"
    )

    expiry_dates.append(result)

    print(result)


expiry_file = output_folder / "expiry_dates.txt"

with open(expiry_file, "w", encoding="utf-8") as file:
    for date in expiry_dates:
        file.write(date + "\n")

print("Expiry Dates Saved Successfully.")
print("File Exists:", expiry_file.exists())
print()


# Task 4: Virtual Environment Information

print("Task 4: Virtual Environment")

print("Create virtual environment using terminal commands.")
print("Activate recharge_env environment.")
print("Upgrade pip and save installed packages.")
print("No additional packages required.")

print("\nSession 17 Completed Successfully!")

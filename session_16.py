
# Session 16: Iterators and Generators

# Task 1: Iterator using iter() and next()

member_ids = [
    "GYM101",
    "GYM102",
    "GYM103",
    "GYM104",
    "GYM105",
    "GYM106"
]

member_iterator = iter(member_ids)

print("Task 1: Gym Member IDs")

for i in range(6):
    print(next(member_iterator))

print("Next Value:", next(member_iterator, "END"))
print()


# Task 2: Using zip() and enumerate()

names = [
    "Rahul",
    "Amit",
    "Priya",
    "Neha",
    "Karan",
    "Riya"
]

plans = [
    "Monthly",
    "Quarterly",
    "Yearly",
    "Monthly",
    "Quarterly",
    "Yearly"
]

fees = [1000, 2500, 8000, 1000, 2500, 8000]

print("Task 2: Gym Membership Details")

for number, (name, plan, fee) in enumerate(
    zip(names, plans, fees), start=1
):
    print(f"{number}. {name} - {plan} - Rs. {fee}")

member_fees = dict(zip(names, fees))

print("Member Fee Dictionary:", member_fees)
print()


# Task 3: Generator using yield

def daily_checkins(days):
    for day in range(1, days + 1):
        checkins = 40 + (day * 7) % 25
        yield checkins


print("Task 3: Daily Gym Check-ins")

checkin_generator = daily_checkins(14)

total_checkins = 0

print("First 3 Check-in Values:")

for i in range(3):
    value = next(checkin_generator)
    print(value)
    total_checkins += value

print("Remaining Check-in Values:")

for value in checkin_generator:
    print(value)
    total_checkins += value

print("Total Check-ins for 14 Days:", total_checkins)
print()


# Task 4: Generator for Membership Renewal Alerts

members = [
    {"name": "Rahul", "days_left": 3},
    {"name": "Amit", "days_left": 10},
    {"name": "Priya", "days_left": 7},
    {"name": "Neha", "days_left": 20},
    {"name": "Karan", "days_left": 1},
    {"name": "Riya", "days_left": 14},
    {"name": "Jay", "days_left": 5},
    {"name": "Meera", "days_left": 8}
]


def renewal_alerts(members):
    for member in members:
        if member["days_left"] <= 7:
            yield (
                f"Renewal Alert: {member['name']} - "
                f"{member['days_left']} days left"
            )


print("Task 4: Membership Renewal Alerts")

alert_generator = renewal_alerts(members)

print("Generator Object:", alert_generator)

alert_count = 0

for alert in alert_generator:
    print(alert)
    alert_count += 1

print("Total Renewal Alerts:", alert_count)

print("\nSession 16 Completed Successfully!")


# Session: Map, Filter, Sorted, Reduce and Lambda

from functools import reduce

# =====================================
# Task 1: Student Marks and Percentages
# =====================================

students = [
    {"name": "Rahul", "marks": 135},
    {"name": "Amit", "marks": 120},
    {"name": "Priya", "marks": 140},
    {"name": "Neha", "marks": 110},
    {"name": "Karan", "marks": 100},
    {"name": "Riya", "marks": 130},
    {"name": "Jay", "marks": 90},
    {"name": "Meera", "marks": 145},
    {"name": "Vikas", "marks": 115},
    {"name": "Pooja", "marks": 125}
]

percentages = list(map(
    lambda s: round((s["marks"] / 150) * 100, 1),
    students
))

print("Task 1: Student Percentages")
print(percentages)
print()


# =====================================
# Task 2: Filter and Top 3 Students
# =====================================

above_75 = list(filter(
    lambda s: (s["marks"] / 150) * 100 > 75,
    students
))

print("Task 2: Students Above 75%")
print("Total Students:", len(above_75))

for student in above_75:
    print(student["name"])

top_3 = sorted(
    students,
    key=lambda s: s["marks"],
    reverse=True
)[:3]

print("Top 3 Students:")

for student in top_3:
    print(student["name"], "-", student["marks"])

print()


# =====================================
# Task 3: Reduce and Fee Payments
# =====================================

fee_payments = [
    5000, 7500, 6000, 8500, 4500,
    9000, 7000, 5500, 8000, 6500
]

total_fees = reduce(
    lambda x, y: x + y,
    fee_payments
)

highest_payment = reduce(
    lambda x, y: x if x > y else y,
    fee_payments
)

print("Task 3: Fee Payments")
print("Total Fees Collected:", total_fees)
print("Highest Single Payment:", highest_payment)
print()



# Task 4: apply_to_all Function


def apply_to_all(func, items):
    return list(map(func, items))


# Convert Names into Title Case

names = [student["name"].lower() for student in students]

title_names = apply_to_all(
    lambda name: name.title(),
    names
)

print("Task 4: Title Case Names")
print(title_names)


# Add 5 Grace Marks (Maximum 150)

marks = [student["marks"] for student in students]

grace_marks = apply_to_all(
    lambda mark: min(mark + 5, 150),
    marks
)

print("Marks After Grace:", grace_marks)


# Convert Percentages into Grades

def assign_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "D"


grades = apply_to_all(
    lambda percentage: assign_grade(percentage),
    percentages
)

print("Student Grades:", grades)

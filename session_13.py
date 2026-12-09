
# Session 13: Recursion + Scope

# Task 1: Society Maintenance Dues

dues_list = [
    2000, 2100, 2000, 2200,
    2100, 2000, 2300, 2100,
    2000, 2200, 2100, 2300
]

def sum_dues(dues_list):
    if len(dues_list) == 0:
        return 0

    return dues_list[0] + sum_dues(dues_list[1:])


total_dues = sum_dues(dues_list)

print("Monthly Maintenance Dues:", dues_list)
print("Total Society Maintenance:", total_dues)
print()


# Task 2: Nested Society Maintenance Dues

nested_dues = [
    [2000, 2100, 2200, 2300],
    [2100, 2200, 2300, 2400],
    [2200, 2300, 2400, 2500]
]

def total_nested(block):
    if len(block) == 0:
        return 0

    item = block[0]

    if type(item) is list:
        current_total = total_nested(item)
    else:
        current_total = item

    return current_total + total_nested(block[1:])


grand_total = total_nested(nested_dues)

print("Nested Floor Dues:", nested_dues)
print("Grand Total:", grand_total)

all_values = [
    amount
    for floor in nested_dues
    for amount in floor
]

print("Sum of All 12 Values:", sum(all_values))
print("Total Matches:", grand_total == sum(all_values))
print()


# Task 3: Recursive Late Fee Calculation

def late_fee_amount(amount, months, depth=0):
    if months == 0:
        print(" " * depth * 4 + "Calculation completed")
        return amount

    updated_amount = amount * 1.02

    print(
        " " * depth * 4
        + f"Month {5 - months}: Rs. {updated_amount:.2f}"
    )

    return late_fee_amount(
        updated_amount,
        months - 1,
        depth + 1
    )


recursive_total = late_fee_amount(2000, 4)

print("Recursive Final Amount:", round(recursive_total, 2))

print("\nUsing For Loop:")

loop_amount = 2000

for month in range(1, 5):
    loop_amount = loop_amount * 1.02
    print(f"Month {month}: Rs. {loop_amount:.2f}")

print("For Loop Final Amount:", round(loop_amount, 2))

print(
    "Both Results Match:",
    round(recursive_total, 2) == round(loop_amount, 2)
)
print()


# Task 4: Global and Local Scope

maintenance_total = 0


def add_due(amount):
    global maintenance_total

    maintenance_total += amount

    print("Added Maintenance Due:", amount)


def local_scope_demo():
    # Uncommenting this line causes UnboundLocalError
    # print(maintenance_total)

    maintenance_total = 500

    print("Local Maintenance Total:", maintenance_total)


print("Global Total Before:", maintenance_total)

add_due(2000)
print("Global Total After First Call:", maintenance_total)

add_due(3000)
print("Global Total After Second Call:", maintenance_total)

local_scope_demo()

print("Global Total After Local Function:", maintenance_total)

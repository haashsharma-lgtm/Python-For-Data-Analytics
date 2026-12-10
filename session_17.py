
# recharge_utils.py

def price_per_gb(price_inr, data_gb):
    return round(price_inr / data_gb, 2)


def validity_label(days):
    if 28 <= days <= 31:
        return "Monthly"
    elif 84 <= days <= 90:
        return "Quarterly"
    else:
        return "Other"

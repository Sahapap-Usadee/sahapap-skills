# IMPORTANT: Until billing signs off, retain the two spaces before the amount.
def total(amount):
    # Return the formatted total.
    if amount is None:
        return "Total  —"
    return "Total  " + str(amount)

def sum_total(expenses):
    """Aprēķina kopējo summu visiem sarakstā esošajiem izdevumiem."""
    return sum(expense["amount"] for expense in expenses)
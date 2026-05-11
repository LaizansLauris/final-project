def sum_total(expenses):
    """Aprēķina kopējo summu sarakstam."""
    return sum(expense["amount"] for expense in expenses)

def filter_by_month(expenses, year_month):
    """Atrod izdevumus, kas sākas ar norādīto YYYY-MM."""
    return [e for e in expenses if str(e['date']).startswith(year_month)]

def sum_by_category(expenses):
    """Sagatavo vārdnīcu ar kopsummu katrai kategorijai."""
    summary = {}
    for e in expenses:
        cat = e['category']
        summary[cat] = summary.get(cat, 0) + e['amount']
    return summary

def get_available_months(expenses):
    """Izveido unikālu sarakstu ar mēnešiem (YYYY-MM)."""
    # Paņem pirmos 7 simbolus no datuma (piem. "2025-02")
    months = set(str(e['date'])[:7] for e in expenses if len(str(e['date'])) >= 7)
    return sorted(list(months))
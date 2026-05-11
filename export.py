import csv

def export_to_csv(expenses, filename="izdevumi.csv"):
    if not expenses:
        return False, "Nav datu, ko eksportēt."
    
    try:
        # utf-8-sig nodrošina, ka Excel pareizi rādīs latviešu burtus
        with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
            fieldnames = ["date", "amount", "category", "description"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            
            writer.writeheader()
            writer.writerows(expenses)
            
        return True, f"Dati veiksmīgi eksportēti uz {filename}"
    except Exception as e:
        return False, f"Kļūda eksportējot: {e}"
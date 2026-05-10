from storage import load_expenses, save_expenses
from logic import sum_total
from datetime import date

# Iepriekš definētas kategorijas atbilstoši projekta prasībām
CATEGORIES = [
    "Ēdiens", 
    "Transports", 
    "Izklaide", 
    "Komunālie maksājumi", 
    "Veselība", 
    "Iepirkšanās", 
    "Cits"
]

def add_expense(expenses):
    """Lietotāja saskarne jauna izdevuma pievienošanai."""
    print("\n--- Pievienot jaunu izdevumu ---")
    
    # 1. Datuma ievade (pēc noklusējuma šodiena)
    today = date.today().strftime("%Y-%m-%d")
    date_input = input(f"Datums (YYYY-MM-DD) [{today}]: ") or today
    
    # 2. Kategorijas izvēle no saraksta
    print("\nPieejamās kategorijas:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"{i}) {cat}")
    
    try:
        cat_choice = int(input(f"Izvēlies kategoriju (1-{len(CATEGORIES)}): "))
        category = CATEGORIES[cat_choice - 1]
        
        # 3. Summas un apraksta ievade
        amount_str = input("Summa (EUR): ")
        amount = float(amount_str)
        
        if amount <= 0:
            print("❌ Kļūda: Summai jābūt pozitīvai.")
            return

        description = input("Apraksts: ")
        
        # 4. Jauna ieraksta izveide
        new_expense = {
            "date": date_input,
            "amount": round(amount, 2),
            "category": category,
            "description": description
        }
        
        expenses.append(new_expense)
        save_expenses(expenses)
        print(f"✓ Pievienots: {date_input} | {category} | {amount:.2f} EUR")
        
    except (ValueError, IndexError):
        print("❌ Kļūda: Nepareiza ievade (summai jābūt skaitlim, kategorijai - no saraksta).")

def show_expenses(expenses):
    """Parāda visus izdevumus formatētā tabulā."""
    if not expenses:
        print("\nSaraksts ir tukšs.")
        return

    print(f"\n{'Datums':<12} {'Summa':>10} {'Kategorija':<20} {'Apraksts'}")
    print("-" * 65)
    for exp in expenses:
        print(f"{exp['date']:<12} {exp['amount']:>8.2f} EUR {exp['category']:<20} {exp['description']}")
    print("-" * 65)
    print(f"KOPĀ: {sum_total(expenses):.2f} EUR ({len(expenses)} ieraksti)")

def show_menu():
    """Parāda galveno izvēlni."""
    print("\n" + "═" * 30)
    print("   IZDEVUMU IZSEKOTĀJS")
    print("" + "═" * 30)
    print("1) Pievienot izdevumu")
    print("2) Parādīt visus izdevumus")
    print("7) Iziet")
    return input("\nIzvēlies darbību (1-7): ")

def main():
    """Galvenā programmas cilpa."""
    expenses = load_expenses()
    while True:
        choice = show_menu()
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "7":
            print("Uz redzēšanos!")
            break
        else:
            print("❌ Nepareiza izvēle, mēģiniet vēlreiz.")

if __name__ == "__main__":
    main()
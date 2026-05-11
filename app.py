import logic
from storage import load_expenses, save_expenses
import export  # Modulis eksportēšanai uz CSV
from datetime import date

# Pieejamās kategorijas
CATEGORIES = ["Ēdiens", "Transports", "Izklaide", "Komunālie maksājumi", "Veselība", "Iepirkšanās", "Cits"]

def add_expense(expenses):
    """Pievieno jaunu izdevumu un saglabā to."""
    print("\n--- Pievienot jaunu izdevumu ---")
    today = date.today().strftime("%Y-%m-%d")
    date_input = input(f"Datums (YYYY-MM-DD) [{today}]: ") or today
    
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"{i}) {cat}")
    
    try:
        cat_choice = int(input(f"Izvēlies kategoriju (1-{len(CATEGORIES)}): "))
        category = CATEGORIES[cat_choice - 1]
        amount = float(input("Summa (EUR): "))
        description = input("Apraksts: ")
        
        new_expense = {
            "date": date_input,
            "amount": round(amount, 2),
            "category": category,
            "description": description
        }
        expenses.append(new_expense)
        save_expenses(expenses)
        print("✓ Pievienots!")
    except (ValueError, IndexError):
        print("❌ Kļūda: Nepareiza ievade.")

def show_expenses(expenses_list, title=None):
    """Attēlo izdevumu sarakstu formatētā veidā."""
    if not expenses_list:
        print("\nSaraksts ir tukšs.")
        return

    if title:
        print(f"\n{title} izdevumi:")
    
    for i, exp in enumerate(expenses_list, 1):
        # Formatējums atbilstoši paraugam: Nr) Datums | Summa | Kategorija | Apraksts
        print(f"{i}) {exp['date']} | {exp['amount']:>6.2f} EUR | {exp['category']:<15} | {exp['description']}")
    
    total = logic.sum_total(expenses_list)
    print(f"Kopā: {total:.2f} EUR ({len(expenses_list)} ieraksti)")

def filter_menu(expenses):
    """Mēneša filtrēšanas izvēlne."""
    months = logic.get_available_months(expenses)
    if not months:
        print("\nNav datu, ko filtrēt.")
        return
    
    print("\nPieejamie mēneši:")
    for i, m in enumerate(months, 1):
        print(f"  {i}) {m}")
    
    try:
        choice = int(input("Izvēlies mēnesi (numurs): > "))
        selected_month = months[choice - 1]
        filtered = logic.filter_by_month(expenses, selected_month)
        show_expenses(filtered, title=selected_month)
    except (ValueError, IndexError):
        print("❌ Nepareiza izvēle.")

def delete_expense(expenses):
    """Ieraksta dzēšanas funkcija."""
    show_expenses(expenses, title="Izdevumi")
    if not expenses: return
    
    try:
        choice = int(input("\nKuru dzēst? (numurs vai 0 lai atceltu): > "))
        if choice == 0: return
        
        idx = choice - 1
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"✓ Dzēsts: {removed['date']} | {removed['amount']:.2f} EUR | {removed['category']} | {removed['description']}")
        else:
            print("❌ Nepareizs numurs.")
    except ValueError:
        print("❌ Lūdzu ievadiet skaitli.")

def main():
    """Galvenais programmas cikls."""
    expenses = load_expenses()
    while True:
        print("\n" + "="*30)
        print("   IZDEVUMU IZSEKOTĀJS")
        print("="*30)
        print("1) Pievienot izdevumu")
        print("2) Parādīt visus izdevumus")
        print("3) Filtrēt pēc mēneša")
        print("4) Kopsavilkums pa kategorijām")
        print("5) Dzēst ierakstu")
        print("6) Eksportēt uz CSV")
        print("7) Iziet")
        
        choice = input("\nIzvēlies darbību: > ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            filter_menu(expenses)
        elif choice == "4":
            summary = logic.sum_by_category(expenses)
            print("\n--- Kopsavilkums pa kategorijām ---")
            if not summary:
                print("Nav datu kopsavilkumam.")
            for cat, total in summary.items():
                print(f"{cat:<20}: {total:>8.2f} EUR")
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            success, message = export.export_to_csv(expenses)
            if success:
                print(f"✅ {message}")
            else:
                print(f"❌ {message}")
        elif choice == "7":
            print("Ardievu!")
            break
        else:
            print("❌ Nepareiza izvēle, mēģiniet vēlreiz.")

if __name__ == "__main__":
    main()
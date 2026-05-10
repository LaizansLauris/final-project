import json
import os

FILE_PATH = "expenses.json"

def load_expenses():
    """Nolasa datus no JSON faila vai atgriež tukšu sarakstu."""
    if not os.path.exists(FILE_PATH):
        return [] # Ja fails neeksistē, atgriež tukšu sarakstu
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    """Saglabā sarakstu JSON failā."""
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        # ensure_ascii=False nodrošina latviešu burtu saglabāšanu
        json.dump(expenses, f, indent=4, ensure_ascii=False)
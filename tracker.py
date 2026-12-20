import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "expenses.csv"


def init_file():
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Type", "Category", "Amount", "Note"])


def add_entry(entry_type):
    category = input("Category (e.g. Food, Travel, Freelance): ").strip() or "General"
    amount = float(input("Amount: ").strip())
    note = input("Note (optional): ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d")

    with DATA_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date_str, entry_type, category, amount, note])
    print("Saved in expenses.csv!")


def show_summary():
    if not DATA_FILE.exists():
        print("No entries yet.")
        return

    income = 0.0
    expense = 0.0
    by_category = {}

    with DATA_FILE.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            amt = float(row["Amount"])
            if row["Type"] == "Income":
                income += amt
            else:
                expense += amt
                cat = row["Category"]
                by_category[cat] = by_category.get(cat, 0.0) + amt

    print(f"\nTotal Income : {income:.2f}")
    print(f"Total Expense: {expense:.2f}")
    print(f"Balance      : {income - expense:.2f}")
    if by_category:
        print("Expenses by Category:")
        for cat, total in by_category.items():
            print(f"  - {cat}: {total:.2f}")


def main():
    init_file()
    while True:
        print("\n1. Add Income\n2. Add Expense\n3. View Summary\n4. Exit")
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            add_entry("Income")
        elif choice == "2":
            add_entry("Expense")
        elif choice == "3":
            show_summary()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()


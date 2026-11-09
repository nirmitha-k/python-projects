import os 
import csv
from datetime import datetime

#csv.reader for accessing rows as lists 
#csv.DictReader for accessing rows as dictionaries using column headers

def load_expenses(path):
    with open(path,'r') as f:
        reader = csv.DictReader(f)
        expenses = []
        for row in reader:
            try:
                parsed_date = datetime.strptime(row["date"],"%Y-%m-%d").date()
                parsed_amount = float(row["amount"])
                clean_row={
                    "date":parsed_date,
                    "category":row["category"],
                    "amount":parsed_amount,
                    "description":row["description"]
                } 
                expenses.append(clean_row)
            except ValueError:
                print(f"skipping bad row {row}")
    return expenses

def save_expenses(path,expense):
    file_is_empty = not os.path.exists(path) or os.path.getsize(path) == 0
        
    with open(path,"a",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=['date','category','amount','description'])

        if file_is_empty:
            writer.writeheader()

        row_to_write = {
            "date": expense["date"].strftime('%Y-%m-%d'),
            "category":expense["category"],
            "amount":expense["amount"],
            "description":expense["description"]
        } 
        
        writer.writerow(row_to_write)
            
def total_by_category(expense):
    totals = {}
    for row in expense:
        key = row["category"]
        totals[key] = totals.get(key,0)+row["amount"]
    return totals

def total_by_date(expense):
    totals = {}
    for row in expense:
        key = row["date"]
        totals[key] = totals.get(key,0)+row["amount"]
    return totals

def total_by_category_and_date(expense):
    totals = {}
    for row in expense:
        key = (row["category"],row["date"])
        totals[key] = totals.get(key,0)+row["amount"]
    return totals

def print_totals(title,totals_dict):
    print(title)
    for key,total in sorted(totals_dict.items(),key=lambda kv: -kv[1]): #sorts the dictionary by value in descending order
        print(f"{total:>8.2f} {key}")

def main():
    while True:
        print("1. Add expesnse")
        print("2. Show totals by category")
        print("3. show totals by date")
        print("4. show totals by category + date")
        print("5. Quit")

        choice = input("enter your choice:").strip()
        print(repr(choice))

        try:

            if choice == "1":
                date =input("enter date(YYYY-MM-DD):")
                date = datetime.strptime(date,"%Y-%m-%d")
                category = input("enter category")
                amount = float(input("enter amount"))
                description = input("enter description")

                data = {
                    "date" : date,
                    "category" : category,
                    "amount" : amount,
                    "description" : description
                }

                save_expenses('expense.csv',data)
            
            elif choice == "2":
                expenses = load_expenses('expense.csv')
                print_totals("Totals by category",total_by_category(expenses))

            elif choice == "3":
                expenses = load_expenses('expense.csv')
                print_totals("Totals by date",total_by_date(expenses))

            elif choice == "4":
                expenses = load_expenses('expense.csv')
                print_totals("Totals by category and date",total_by_category_and_date(expenses))
            
            elif choice == "5":
                break
            else:
                print("invalid choice")
            
        except ValueError:
            print("valueError")

if __name__ == "__main__":
    main()
            

# kv = ('food', 100.5)

# kv[0]  # 'food'   (the key)
# kv[1]  # 100.5    (the value)
# -kv[1] # -100.5   (negated value)   
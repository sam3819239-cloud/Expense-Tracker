import json
def load_expenses():
    try:
        with open ("expense.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]
    
def save_expenses(expenses):
    with open("expense.json", "w") as file:
        json.dump(expenses, file , indent=4)
        
def add_expense(expenses):
    amount = float(input("Enter amount:"))
    category = input("Enter category:")
    description=input("Enter description:")
    
    expense={
        "id" : max([e["id"]for e in expenses], default=0) + 1,
        "amount": amount,
        "category": category,
        "description" : description,}
    
    expenses.append(expense)
    save_expenses(expenses)
    
    print("Expense added successfully")
    
def view_expense(expenses):
    if not expenses:
        print("No expenses found!")
        return
    for item in expenses:
        print("----------------------------------------------------------")
        print("ID:",item["id"])
        print("Amount:",item["amount"])
        print("Category:",item["category"])
        print("Description",item["description"])
        
def total_expense(expenses):
    total = 0
    
    for item in expenses:
        total+=item["amount"]
    print("Total Expenses:",total,"PKR")
    
def delete_expenses(expenses):
    view_expense(expenses)
    
    if not expenses:
        return
    expenses_id = int(input("Enter expense ID to delete:"))
    
    for item in expense:
        if item["id"]==expenses_id:
            expenses.remove(item)
            save_expenses(expense)
            print("Expense Delete Successfully!")
            return
    print("Expense ID not found")
    
expense = load_expenses()

while True:
    print("---------------EXPENSE TRACKER--------------------")
    print("1.Add Expense")
    print("2.View Expenses")
    print("3.Total Expense")
    print("4.Delete Expense")
    print("5.Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expense)

    elif choice == "2":
        view_expense(expense)

    elif choice == "3":
        total_expense(expense)

    elif choice == "4":
        delete_expenses(expense)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
    
    
        
    
        
        
        
        
        
        
        
        
        

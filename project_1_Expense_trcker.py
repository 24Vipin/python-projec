expenses = []  # list of expenses in form of dictionaries
print("Welcome to Expenses Tracker")

while True:
    print("\n====Menu====")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. Delete an Expense")
    print("4. View Total Expenses")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    # Add Expense
    if choice == "1":
        date = input("Enter date (mm/dd/yyyy): ")
        item = input("Enter Expense item: ")
        amount = float(input("Enter amount: $"))
        expense = {"date": date, "item": item, "amount": amount}
        expenses.append(expense)
        print("\nExpense added successfully.")
        
    # View all Expenses
    elif choice == "2":
        if not expenses:
            print("No expenses to show.")
        else:
            print("\n====All Expenses====")
            for idx, expense in enumerate(expenses, start=1):
                print(f"{idx}. {expense['date']} - {expense['item']} - ${expense['amount']:.2f}")
                
    # Delete an Expense
    elif choice == "3":
        if not expenses:
            print("No expenses to delete.")
        else:
            print("\n====Delete Expense====")
            for idx, expense in enumerate(expenses, start=1):
                print(f"{idx}. {expense['date']} - {expense['item']} - ${expense['amount']:.2f}")
            del_idx = int(input("Enter the number of the expense to delete: "))
            if 1 <= del_idx <= len(expenses):
                deleted_expense = expenses.pop(del_idx - 1)
                print(f"Deleted expense: {deleted_expense['date']} - {deleted_expense['item']} - ${deleted_expense['amount']:.2f}")
            else:
                print("Invalid index.")
                
    # View Total Expenses
    elif choice == "4":
        total = sum(expense['amount'] for expense in expenses)
        print(f"\nTotal Expenses: ${total:.2f}")
        
    # Exit
    elif choice == "5":
        print("Exiting Expenses Tracker. Goodbye!")
        break
        
    else:
        print("Invalid choice. Please try again.")
    
    # Match-case (Python 3.10+)
    match choice:
        case "1":
            print("You chose to add an expense.")
        case "2":
            print("You chose to view all expenses.")
        case "3":
            print("You chose to delete an expense.")
        case "4":
            print("You chose to view total expenses.")
        case "5":
            print("You chose to exit.")
        case _:
            print("Invalid choice detected in match-case.")
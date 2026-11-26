import json 

def add_expense(expenses):
        
        expense_name = input("Enter expense name: ")

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
              print("Amount must be greater than 0!")
              return
        
        except ValueError:
            print("Please enter a valid amount!")
            return

        
        category = input("Enter category: ")
    
        expense = [expense_name, amount, category]
    
        expenses.append(expense)

        print("Your expense added successfully")

def view_expenses(expenses):
      
      print("\n===== ALL EXPENSES =====")

      for i, expense in enumerate(expenses,start=1):
        print(
            f"{i}. {expense[0]} | "
            f"₹{expense[1]:.2f} | "
            f"{expense[2]}"
        )

def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total+=expense[1]

    return total



def category_summary(expenses):

     categories = {}

     for expense in expenses:

          amount = expense[1]
          category = expense[2]

          if category in categories:
               
               categories[category]+=amount

          else:

               categories[category]=amount

     return categories

def delete_expense(expenses):

    view_expenses(expenses)

    if not expenses:
        return


    try:

        choice = int(input("Enter the expense-no to delete: "))


    except ValueError:

        print("Please enter a valid choice!")
        return

    if 1 <= choice <=  len(expenses):
        removed = expenses.pop(choice-1)
        print(f"\n Deleted: {removed[0]}   deleted successfully:")

    else:
        print("\nInvalid expense number!")


def update_expense(expenses):

    view_expenses(expenses)

    if not expenses:
        return
    

    try:
    
            choice = int(input("Enter the expense-no to update: "))
    
    
    except ValueError:
    
            print("Please enter a valid choice!")
            return

    if 1 <= choice <= len(expenses):

        index = choice - 1

        expense_name = input("Enter new expense name: ")
        try:
            amount = float(input("Enter new amount: "))

            if amount <= 0:
              print("Amount must be greater than 0!")
              return

        except ValueError:
            print("Please enter a valid amount!")
            return

        category = input("Enter new category: ")

        expenses[index] = [expense_name, amount, category]

        print("\nExpense updated successfully!")

    else:
        print("\nInvalid expense number!")

def search_expenses(expenses):

    category = input("Enter the category you want to search: ")

    found = False

    print(f"\n===== EXPENSES IN {category.upper()} =====")

    for i,expense in enumerate(expenses,start=1):

        if expense[2].lower()==category.lower():

            print(
                f"{i}. {expense[0]} | "
                f"₹{expense[1]:.2f} | "
                f"{expense[2]}"
            )

            found = True

    if not found:
        print("No expenses found in this category.")

def save_expense(expenses):

    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=4)


def load_expenses():

    try:
        with open("expenses.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

expenses = load_expenses()  

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Summary")
    print("5. Delete entry")
    print("6. Update entry")
    print("7. Search expense")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)
        save_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        total = calculate_total(expenses)
        print(f"\nTotal Expense: ₹{total:.2f}")

    elif choice == "4":
        categories = category_summary(expenses)

        print("\n===== CATEGORY SUMMARY =====")

        for category, amount in categories.items():
            print(f"{category} : ₹{amount:.2f}")

    elif choice == "5":
        delete_expense(expenses)
        save_expense(expenses)

    elif choice == "6":
        update_expense(expenses)
        save_expense(expenses)

    elif choice == "7":
        search_expenses(expenses)

    elif choice == "8":
        print("\nThank you for using Expense Tracker!")
        break
    else:
        print("\nInvalid choice!")        


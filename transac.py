balance=0
transactions=[]
id=8181
passw="1910"
attempts=0
max_attempts=3

while attempts < max_attempts:
    idin=int(input("Enter your ID: "))
    passin=input("Enter your password: ")
    if idin!=id or passin!=passw:
        attempts+=1
        remaining=max_attempts-attempts
        if remaining>0:
            print(f"Invalid ID or password. {remaining} attempts remaining.")
        else:
            print("Maximum attempts exceeded. Exiting.")
            exit()
    else:
        print("Login successful. Welcome to the Personal Finance Tracker!")
        break

while True:
    print("1. View Balance")
    print("2. Add Income")
    print("3. Add Expense")
    print("4. View Transactions")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")

    if choice == '1':
        print(f"\nCurrent Balance: ₹{balance:.2f}")

    elif choice == '2':
        amount = float(input("Enter income amount: ₹"))
        balance += amount
        transactions.append(f"Income: +₹{amount:.2f}")
        print(f"Added income of ₹{amount:.2f}")

    elif choice == '3':
        amount = float(input("Enter expense amount: ₹"))
        balance -= amount
        transactions.append(f"Expense: -₹{amount:.2f}")
        print(f"Added expense of ₹{amount:.2f}")

    elif choice == '4':
        print("\n--- Transaction History ---")
        for transaction in transactions:
            print(transaction)
        if not transactions:
            print("No transactions recorded.")

    elif choice == '5':
        print("Exiting the Personal Finance Tracker. Goodbye!")
        break

    else:
        print("Invalid option. Please choose a number between 1 and 5.")

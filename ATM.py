
balance = 5000

print("Welcome to ATM!")

while True:

    print("\nWhat you like to do ?")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Your account balance is :", balance)

    elif choice == "2":
        amount = float(input("How much money you deposit ?"))

        if amount > 0:
            balance = balance + amount
            print("Money deposited successfully!")
            print("Your balance is :", balance)
        else:
            print("Please enter a valid amount:")

    elif choice == "3":
        amount = float(input("How much money you withdraw? "))

        if amount <= 0:
            print("Please enter a valid amount.")

        elif amount > balance:
            print("You don't have enough balance")

        else:
            balance = balance - amount
            print("Please get cash.")
            print("balance is Rs.", balance)

    elif choice == "4":
        print("Thank you for visiting")
       
        break

    else:
        print("Invalid choice. Please try again.")

balance = 1000.0
correct_pin = "1234"

pin = input("Enter your PIN: ")

if pin == correct_pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"Your current balance is: ₹{balance:.2f}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            if amount > 0:
                balance += amount
                print(f"₹{amount:.2f} deposited successfully.")
                print(f"New balance: ₹{balance:.2f}")
            else:
                print("Invalid amount.")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                print("Invalid amount.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print(f"₹{amount:.2f} withdrawn successfully.")
                print(f"Remaining balance: ₹{balance:.2f}")

        elif choice == "4":
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid choice. Please select 1-4.")

else:
    print("Incorrect PIN. Access denied.")
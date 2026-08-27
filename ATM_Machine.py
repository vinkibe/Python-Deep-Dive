account = {
    "name": "John Doe",
    "balance": 10000,
    "pin": "1234",
    "type": "Savings"
}

print("===MINI ATM===")

pin = input("Enter your PIN: ")

if pin == account["pin"]:
    while True:
        print("****ATM MENU****")
        print("1. Check Balance :")
        print("2. Deposit Money :")
        print("3. Widthraw Money :")
        print("4. Account Details :")
        print("5. EXIT :")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your account balance is: ", account["balance"])

        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            if amount > 0:
                account["balance"] += int(amount)
                print("Amount deposited successfully.")
                print("New balance is: ", account["balance"])
            else:
                print("Invalid amount.")

        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if amount > 0 and int(amount) <= int(account["balance"]):
                account["balance"] -= int(amount)
                print("Amount withdrawn successfully.")
                print("New balance is: ", account["balance"])
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("Account Details:")
            print("\nAccount name: ", account["name"])
            print("\nAccount balance: ", account["balance"])
            print("\nAccount type: ", account["type"])

        elif choice == "5":
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.") 
    
else:
    print("Invalid Pin")
    print("Access Denied")
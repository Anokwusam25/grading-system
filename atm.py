class ATM:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def check_balance(self):
        print(f"Your current balance is: ${self.balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"${amount:.2f} deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"${amount:.2f} withdrawn successfully.")

def main():
    atm = ATM(initial_balance=1000)  # Starting with $1000 for demo
    print("Welcome to the Python ATM!")

    while True:
        print("\nPlease choose an option:")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            atm.check_balance()
        elif choice == '2':
            try:
                amount = float(input("Enter amount to deposit: $"))
                atm.deposit(amount)
            except ValueError:
                print("Invalid amount.")
        elif choice == '3':
            try:
                amount = float(input("Enter amount to withdraw: $"))
                atm.withdraw(amount)
            except ValueError:
                print("Invalid amount.")
        elif choice == '4':
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()

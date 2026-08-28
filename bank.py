class BankAccount:
    def __init__(self, name, balance):
        self.__name = name          # Private attribute
        self.__balance = balance    # Private attribute

    # Credit method
    def credit(self, amount):
        self.__balance += amount
        print(f"₹{amount} credited successfully.")

    # Debit method
    def debit(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} debited successfully.")
        else:
            print("Insufficient balance!")

    # Display account details
    def display(self):
        print("\nAccount Details")
        print("----------------")
        print("Account Holder:", self.__name)
        print("Current Balance: ₹", self.__balance)


# Main Program
name = input("Enter Account Holder Name: ")
balance = float(input("Enter Initial Balance: ₹"))

account = BankAccount(name, balance)

credit_amount = float(input("Enter amount to credit: ₹"))
account.credit(credit_amount)

debit_amount = float(input("Enter amount to debit: ₹"))
account.debit(debit_amount)

account.display()   
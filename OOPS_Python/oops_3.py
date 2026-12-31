# 1. Encapsulation
# Definition: Encapsulation is the process of wrapping data (variables) and methods (functions) together inside a class.

# It also helps protect data from being accessed or modified directly.

# Think about a bank account.
# - You have an account balance.
# - You can deposit money.
# - You can withdraw money.
# - You cannot directly change your balance from outside the bank system.
# This is an example of encapsulation.

class BankAccount:

    def __init__(self, name, balance):
        # Public variable
        self.name = name

        # Protected variable
        self._account_type = "Savings"

        # Private variable
        self.__balance = balance

    # Public method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited:", amount)

    # Public method
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")


# Creating object
account = BankAccount("Meghana", 5000)

# Accessing public variable
print("Name:", account.name)

# Accessing protected variable (possible, but conventionally avoided)
print("Account Type:", account._account_type)

# Accessing private data through getter
print("Balance:", account.get_balance())

# Depositing money
account.deposit(2000)

# Withdrawing money
account.withdraw(1000)

# Updating balance using setter
account.set_balance(8000)

print("Final Balance:", account.get_balance())
# 3. Polymorphism
# Definition: Polymorphism means one name having many forms.

# The same method can behave differently depending on the object or situation.
# Real-life example
# Think about a person who has different roles:
# - At home – A son or daughter.
# - At college – A student.
# - At work – An employee.
# The same person behaves differently in different situations.


class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


class Cow:

    def sound(self):
        print("Cow moos")


# Creating objects
animals = [Dog(), Cat(), Cow()]

# Same method, different behaviour
for animal in animals:
    animal.sound()


#     4. Abstraction
# Definition: Abstraction means hiding internal implementation details and showing only the necessary features to the user.
# Real-life example
# Think about an ATM machine.
# - You insert your card.
# - Enter your PIN.
# - Withdraw money.
# You don't need to understand how the ATM processes everything internally.

# That is abstraction.


from abc import ABC, abstractmethod


# Abstract class
class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass


# Child class
class BankATM(ATM):

    def withdraw(self, amount):
        print("Processing withdrawal...")
        print("Withdrawn amount:", amount)


# Creating object
atm = BankATM()

atm.withdraw(2000)
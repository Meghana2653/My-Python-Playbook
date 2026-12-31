# 2. Inheritance
# Definition: Inheritance is a concept where one class acquires the properties and methods of another class.

# Types of inheritance
# 1. Single Inheritance – One child class inherits from one parent class.
# 2. Multiple Inheritance – One child class inherits from multiple parent classes.
# 3. Multilevel Inheritance – A class inherits from a child class, forming multiple levels.
# 4. Hierarchical Inheritance – Multiple child classes inherit from one parent class.
# 5. Hybrid Inheritance – Combination of different inheritance types.

class Parent:

    def house(self):
        print("Parent owns a house")


class Child(Parent):

    def car(self):
        print("Child owns a car")


obj = Child()

obj.house()  # Inherited method
obj.car()    # Child's own method


# Single Inheritance



class Parent:
    def house(self):
        print("Parent owns a house")

class Child(Parent):
    def car(self):
        print("Child owns a car")

obj = Child()

obj.house()
obj.car()
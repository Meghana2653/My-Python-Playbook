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


# 2. Multiple Inheritance

class Father:
    def father_property(self):
        print("Father owns a car")

class Mother:
    def mother_property(self):
        print("Mother owns a house")

class Child(Father, Mother):
    def child_property(self):
        print("Child owns a bike")

obj = Child()

obj.father_property()
obj.mother_property()
obj.child_property()


# 3. Multilevel Inheritance

class Grandfather:
    def grandfather_property(self):
        print("Grandfather owns land")

class Father(Grandfather):
    def father_property(self):
        print("Father owns a house")

class Child(Father):
    def child_property(self):
        print("Child owns a bike")

obj = Child()

obj.grandfather_property()
obj.father_property()
obj.child_property()


# 4. Hierarchical Inheritance

class Parent:
    def house(self):
        print("Parent owns a house")

class Son(Parent):
    def bike(self):
        print("Son owns a bike")

class Daughter(Parent):
    def car(self):
        print("Daughter owns a car")

obj1 = Son()
obj2 = Daughter()

obj1.house()
obj1.bike()

obj2.house()
obj2.car()


# 5. Hybrid Inheritance

class Father:
    def father_property(self):
        print("Father owns a car")

class Mother:
    def mother_property(self):
        print("Mother owns a house")

class Son(Father):
    def son_property(self):
        print("Son owns a bike")

class Daughter(Father):
    def daughter_property(self):
        print("Daughter owns a laptop")

class Child(Son, Mother):
    def child_property(self):
        print("Child owns a mobile")

obj = Child()

obj.father_property()
obj.mother_property()
obj.son_property()
obj.child_property()
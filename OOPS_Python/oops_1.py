# OOPS in python 

# In Python, oops usually refers to OOPs (Object-Oriented Programming).

# OOPs is a programming concept where we organize code using classes and objects.
# 4 Main Pillars of OOPs
# 1. Encapsulation – Wrapping data and methods together inside a class.
# 2. Inheritance – One class acquiring properties and methods of another class.
# 3. Polymorphism – One method behaving differently in different situations.
# 4. Abstraction – Hiding implementation details and showing only essential features.
# Basic OOPs Concepts
# Concept	Meaning
# Class	Blueprint for creating objects
# Object	Instance of a class
# Constructor	Initializes an object (__init__)
# self	Refers to the current object
# Method	Function inside a class
# Attribute	Variable inside a class


class Student:
    name = "John Doe"  # Class attribute

s1 = Student()  # Creating an object of the Student class
print(s1.name)  # Accessing the class attribute

s2 = Student()  # Creating another object of the Student class
print(s2.name)  # Accessing the class attribute for s2
s2.name = "Jane Smith"  # Changing the class attribute for 
s2
print(s2.name)  # Accessing the modified class attribute for s2


class Car:                     # class
    color = "pink"
    brand = "porsche"

car1 = Car()                   # odj
print(car1.color)
print(car1.brand)



# --init-- function


class Animal:
    def __init__(self, species, habitat):
        print(f"Creating an Animal: {species} that lives in {habitat}")
        self.species = species  # Instance attribute
        self.habitat = habitat  # Instance attribute

a1 = Animal("Lion", "Savannah")  # Creating an object of the Animal class
print(a1.species)  # Accessing the species attribute


class Person:
    def __init__(self, name, age):  # Constructor method
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute
p1 = Person("Alice", 30)  # Creating an object
p2 = Person("Bob", 25)    # Creating another object
print(p1.name , p1.age)  # Accessing attributes
print(p2.name , p2.age)  # Accessing attributes


class Student:
    def __init__(self, fullname):
        self.name = fullname

    def hello(self):
        print("hello", self.name)

s1 = Student("karan")
s1.hello()


# static method

class Student:
    @staticmethod
    # decorator
    def college():
        print("ABC College")

Student.college()
s1 = Student("karan")
s1.college()
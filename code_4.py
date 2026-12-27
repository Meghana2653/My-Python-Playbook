
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"Hello, {name}!")
print(f"Next year, you will be {age + 1} years old.")

price1 = float(input("Enter price of product 1: "))
price2 = float(input("Enter price of product 2: "))
price3 = float(input("Enter price of product 3: "))

total = price1 + price2 + price3
average = total / 3

print("Total Bill Amount:", total)
print("Average Price:", average)

#few assignments operators
x = 10
x += 5  # equivalent to x = x + 5
print("Value of x after += 5:", x)

x -= 3  # equivalent to x = x - 3
print("Value of x after -= 3:", x)

x *= 2  # equivalent to x = x * 2
print("Value of x after *= 2:", x)


# Extra practice - F-Strings and Assignment Operators

student = input("Enter student name: ")
marks = int(input("Enter marks: "))

print(f"Student name is {student}")
print(f"Student scored {marks} marks")

# Calculating salary

salary = float(input("Enter your monthly salary: "))
bonus = 2000

final_salary = salary + bonus
print(f"Salary after bonus: {final_salary}")

# Calculating discount

original_price = float(input("Enter product price: "))
discount = 100

final_price = original_price - discount
print(f"Final price after discount: {final_price}")

# Assignment operators

a = 20

a += 10  # adding 10
print("After addition:", a)

a -= 5  # subtracting 5
print("After subtraction:", a)

a *= 2  # multiplying by 2
print("After multiplication:", a)

a /= 5  # dividing by 5
print("After division:", a)

a = 10
a %= 3  # finding remainder
print("After modulus:", a)

# Combining variables using f-strings

product = "Laptop"
quantity = 2
price = 45000

total_amount = quantity * price

print(f"Product: {product}")
print(f"Quantity: {quantity}")
print(f"Price: {price}")
print(f"Total Amount: {total_amount}")

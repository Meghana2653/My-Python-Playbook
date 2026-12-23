age =input("Enter your age: ") #taking input from user

print(age, type(age)) #printing user input and type of variable

# after one year
#print(age+1) 
# # this will give error because age is string variable and we are trying to add integer to string

# then here comes the typecasting
new_age = int(age) +1 # typecasting string to integer and adding 1
print(new_age, type(new_age)) #printing new age and type of variable
print(1+2.5) # = 3.5 (implicit typecasting)
print(1+int(2.5)) # = 3 (explicit typecasting)

#sum
a=int(input("Enter a: ")) #taking input from user and typecasting to integer
b=int(input("Enter b: ")) #taking input from user and typecasting to integer

sum = a+b #adding two integer variables
print("Sum of a and b is: ", sum) #printing sum of two integer variables
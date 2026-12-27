# functions 
price = 100
new_price = price + (price * 0.10) 
print("New price with tax:", new_price) 

def sum(a, b):
    return a + b    

result = sum(5, 10)
print("Sum:", result)   

def calc_gst(price):
    gst = price + price * 0.18
    return gst

gst_amount = calc_gst(100)
print("GST amount:", gst_amount)   

print("hello")
print(len([1,3,5,7,9])) 
print(min([1,3,5,7,9]))
print(max([1,3,5,7,9]))



import math

print(math.sqrt(16))
print(math.log(100, 10))

import random

print(random.randint(1, 100))
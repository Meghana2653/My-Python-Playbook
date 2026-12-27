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
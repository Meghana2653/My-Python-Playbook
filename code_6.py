# complex , non- primitive
# list, tuple, set, dict

import math


mark = [10, 20, 30, 40, 50]

print(mark, type(mark))
print(len(mark))
print(mark[0],  mark[4])
print(mark[-1], mark[-5:])

for score in mark:
    print(score)    

mark.append(60)
print(mark)
mark.insert(0, 5)
print(mark)


# Tuple - immutable
m = (10, 20, 30, 40, 50, 50)
print(m, type(m))
print(len(m))
print(m[0],  m[4])
print(m.index(50))
print(m.count(50))  

max= 10 , 20 ,30, 40, 50
print(max, type(max))


# Set - unordered, unique
s = {10, 20, 30, 40, 50, 50}
print(s, type(s))   
print(len(s))


# Dictionary - key value pair
# dict = {key1: value1, key2: value2, key3: value3}
d = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five'}
print(d, type(d))  

dict = {'math': 90, 'science': 80, 'english': 70, 'social': 60}
print(dict, type(dict))  
print(len(dict))
print(dict['math'])

dict['math'] = 100
print(dict)
print(dict['math'])  # This line has a typo; it should be print(dict['math'])
for key in dict:
    print(key, dict[key])   



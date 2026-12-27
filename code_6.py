# complex , non- primitive
# list, tuple, set, dict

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
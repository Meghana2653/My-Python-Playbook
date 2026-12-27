age =19

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


counter = 1
while counter <= 10:
    print("You got the job")
    counter += 1

i = 1
while i <= 10:
    print(i)
    i += 1

i = 1
while i <= 10:
    print(i * "*")
    i += 1    

#for loops

for i in range(5):
    print(i)


for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is even")
print("-----------------------")
for i in range(2,11,2):
    print(i, "is even") 

for i in range(1, 51):
    if(i == 21):
        break
    if(i % 3 == 0):
        print(i)

for i in range(1, 51):
    if(i == 21):
        continue
    if(i % 3 == 0):
        print(i)
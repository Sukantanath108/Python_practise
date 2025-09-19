print("Today is day-04 of python.actually its 2nd")

a1 = "string1"
a2 = "stirng2"
s = a1 + a2
print(s)
print("the following line is a string in quotations \"May you follow the field of reels\"")

print(a1[:-1]+a2[:-1]) # print everything except last strings 1 and 2
print(len(a1))
print(len(a1)+len(a2))

print("printing all the characters in a loop")
for char in a1:
    print(char)

import random
print("printing random num")
random_num = random.randrange(32,40) #prints num in range of 32 to 40
print(random_num)

x = int(2.99995)
print(x)
y = str(x)
print(len(y))
for i in range(len(y)):
    if i<=5:
        print("This is great and loop only running once since len(y) is 1")
    else:
        print("break loop")
        break
    
x1 = 2.99995
print(x1)
y1 = str(x1)
print(f'loop will be {len(y1)} times')
for i in range(len(y1)):
    if i<=2:
        print("This is great")
    else:
        print("break loop")
        break

free = "free pussy"

for name in range(len(free)):
    if 'pussy' in free:
        print("you want pussy!")
    else:
        print("die!")

free1 = "free"

for name in range(len(free1)):
    if 'pussy' not in free1:
        print("you didnt get pussy!")
    else:
        print("die!")
    
center_mod = 'We_did_it_right!'

print(len(center_mod)) # 16
print(len(center_mod.center(100))) #16 , moves 100-16 or 84 to position the strings
print(center_mod.center(100))
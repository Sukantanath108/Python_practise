a = "Hello, World!"
b = a.split(",")
c = a.split(":")
print(b)
print(c)

for i in range(len(a)):
    print(i)
    print(a[i:])
    # skips first letter

    
for i in range(len(a)):
    x = a[:-i]
    # skips last letter
    print(x)

for i in range(len(a)):
    x = a[:i+1] # without i+1, the loop skips the last letter
    # starts printing letter wise from forward
    print(x)

for i in range(len(a)):
    x = a[len(a)-1-i::-1]
    # starts printing letter wise from backward
    print(x)
    # print(a[::-1]) for printing the whole thing in reverse


# i goes from 0 to 12 index as len(a) is 13
# 12::-1
# 11::-1
# 10::-1
# like this the backwise slicing occurs
   
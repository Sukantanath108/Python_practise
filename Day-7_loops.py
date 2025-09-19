name = 'Sukanta_Nath'

for i in name:
    print(i, end=", ")

for n in name:
    print(n)

n = int(input("\nenter a number:"))
print(type(n))
sum = 0
for j in range(n+1):
    sum += j**2
print("The sum square of the numbers is-", sum)

sum1 = 0
for k in range(1, n+1):
    sum1 += k
print(f"The sum of the numbers is {sum1}")

cod = ['mw1', 'mw2', 'mw3', 'mw4', 'blkops1', 'blkops2']
for i in cod:
    print(i)
    for j in i:
        # i is getting the values of strings, for j in i(it has the list now), so output will be character
        print(j)

for i in range(0,100,10):
    print(i)


def mul(x, y):
    return x * y

print(mul(15,10))

# can do the same thing in lambda
print(lambda x, y: (x *y), (15*10))
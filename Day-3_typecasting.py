#Explicit typecasting

'''when we do manual typecasting using int(),float()'''

x = '12'
y = '24'
a = x + y
b = int(x+y)
c = float(x+y)

print(type(a),type(b),type(c))

print(int(x)+int(y))
print(a,b,c)


# Results -
#<class 'str'> <class 'int'> <class 'float'>
#36
#1224 1224 1224.0

#implicit typecasting

'''python does internal typecasting into higher data type to prevent data loss'''

k = 1.56
j = 12
print(k+j)

l = "12"
# print(j + l) -- if we try this
#TypeError: unsupported operand type(s) for +: 'int' and 'str

#but this works --
print(str(k)+str(j)+str(l)) #-->1.561212
# print(str(k)+9.82784) 
# TypeError: can only concatenate str (not "float") to str
print(str(k)+str(9.82784)) #--> 1.569.82784

print(f"this {k} is a float value") #this is f-string
print(f"this {l} is a str value")
print(f"this {j} is a int value")
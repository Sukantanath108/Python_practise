''' 
Normally, when you create a variable inside a function, that variable is local, and can only be used inside that function.

To create a global variable inside a function, you can use the global keyword

'''

def varabile():
    global x
    x = 100
    y = 12
    global z 
    z = {'nigga'}
    print("The value of global X inside function:",x)
    x = 15
    print(x)
    print(z)

varabile()

print("outside:",x)
# print("y doesnt have any value, so error will pop up",y)
l = ['buy', 'dying', 'light']
set = {'buy', 'dying', 'light'}
tp = ('buy', 'dying', 'light')
dict = dict(buy='game', price=80, what_to_do='buy')

print(type(dict), type(set), type(l), type(tp))

#Negative indexing means start from the end
#-1 refers to the last item, -2 refers to the second last item etc.

if 'buy' in l:
    print("yes")

print(l)
l[1:3] = ['dawg', 'god']
print(l)
l.insert(4, 'meow')
print(l)

x = l.append('102')  #to add something at the end of the list, we use append
print(x)  #.append() always returns None — it doesn’t give back the new list.

# l.append(10,20) TypeError: list.append() takes exactly one argument (2 given)
l.append(10)
print(l)

l1 = ['buy2', 'dying2', 'light2']
l1.extend(l)
print(l1)
'''
The extend() method does not have to append lists, you can add any iterable object
(tuples, sets, dictionaries etc.).
'''
print(dict)
l1.extend(dict)
print(l1)

for i in l1:
    if isinstance(i, int) and i <= 5:
        print(i)
    elif isinstance(i, str):
        print(i + ' bruh')

empt = []
for name in l1:
    empt.append(name)
print(empt)
print(type(empt))

#empt.pop(buy) .pop() expects index not str #removes last element from list unless specified which one
empt.pop()
empt.pop(-2)
print(empt)

j = 0
while j < len(empt):
    print(empt[j])
    j += 1

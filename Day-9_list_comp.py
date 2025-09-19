list1 = ['buy2', 'dying2', 'light2', 'buy', 'dawg']
[print(x) for x in list1]
list2 = []
vowel = ['a', 'e', 'i', 'o', 'u']
for things in list1:
    if any(item in things for item in vowel):
        list2.append(things)
print(list2)

"""
vowel is a list (['a','e','i','o','u']).

list1 is another list of words.

The condition is asking: “is the entire list ['a','e','i','o','u'] inside list1?”
→ That will always be False, because list1 doesn’t contain that whole list as a single element.
"""

# we want to check if the things got anything that contains the vowels

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)

print(newlist)

#converting this
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
new_ft = [item for item in fruits if 'a' in item]
print(new_ft)

# *** newlist = [expression for item in iterable if condition == True] ***

ll1 = [x for x in range(0, 100, 10)]
print(ll1)
y = [k if k != 'apple' else 'bananu' for k in fruits]
print(y)

ll1.sort(reverse=True)
print(ll1)
ll1.sort(reverse=False)
print(ll1)


# we can make our own sorting function

def sort_my_math(x):
    return 50 - abs(x)
ll1.sort(key=sort_my_math)
print(ll1)

class Solution(object):
    def isHappy(self, n):
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = sum(int(i) ** 2 for i in str(n))
        return True


# for leet-code happy number

# Match-case Problem

x = int(input("Enter your number:"))

match x:
    case 0:
        print("X is zero")
    case 4:
        print("you found it!!")
    case _ if x != 90:
        print(x, "is not a happy number")
    case _ if x != 80:
        print(x, "is not 80")
    case _:  # default
        print(x)

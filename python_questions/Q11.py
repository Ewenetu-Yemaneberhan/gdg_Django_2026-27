# recieve a non negative integer value x
# find square root of x
# round it down to nearest integer using int or floor function
# and return that integer
# 
# 


def getSquareRoot(num):
    if num < 2:
        return num

    left = 1
    right = num // 2

    while left <= right:
        mid = (left + right) // 2

        square = mid * mid

        if square == num:
            return mid

        elif square < num:
            left = mid + 1

        else:
            right = mid - 1

    return right

x = int(input("Enter a number: "))

result = getSquareRoot(x)

print(f"Sqaure root of {x} is: {result}")


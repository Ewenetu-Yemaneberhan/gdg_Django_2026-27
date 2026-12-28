# given an integer x check if its a palindrome or not
# it should read left from right and compare it from right to left
# if its correct then its a palindrome
# else its not a palindrome
# should i use a for loop or a while loop to check each digits of the number
# 
#

x = int(input("Enter a number: "))

def checkPalindrome(num):
    reversed_num = 0
    temp = num
    while(temp != 0):
        digit =  temp % 10
        reversed_num = reversed_num * 10 + digit
        temp = temp // 10

    if reversed_num == num:
        return True

    else:
        return False

check = checkPalindrome(x)

print(f"{x} is a palindrome: {check}")
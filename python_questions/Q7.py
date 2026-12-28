# first i recieve a number from the user
#that number will determine the size of the array and the content
#if 1 then the size will be one and the value of a[o/i] = "1"
#if its 3 it will fulfill the condition of it being divisible by the three so the third element value will be "Fizz"
#f its 5 it will fulfill the condition of it being divisible by the three  and also by 5 so the third element value will be "Fizz" and the fifth will be "Buzz"
#and at last if tis 15 since thats the lcm of 3 and 5 then that value will be "FizzBuzz"


n = int(input("Enter a number: "))


def get_answer(num):
    answers = []
    for i in range(1, num + 1):
        if i % 3 == 0 and i % 5 == 0:
            answers.append("FizzBuzz")
        
        elif i % 3 == 0:
            answers.append("Fizz")

        elif i % 5 == 0:
            answers.append("Buzz")

        else:
              answers.append(str(i))

    return [answer for answer in answers]

answer = get_answer(n)
print(f"Output: {answer}")
#have an integer array callled nums
#have a function that shifts all zeros within that array to the end
#don't create another array shift it in place
#it should not affect the relative order of non-zero elements
#
#
#

nums = list(map(int, input("Enter numbers: ").split()))


def shiftZero(numbers):
    j = 0

    for i in range(len(numbers)):
        if numbers[i] != 0:
            numbers[j] = numbers[i]
            j += 1

    while j < len(numbers):
        numbers[j] = 0
        j += 1

    return numbers

shiftZero(nums)

print(f"Output: {nums}")

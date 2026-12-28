# have an array of integers and an integer variable
# check the elements of the array that will sum up to give the integer variable target
# one element can only be used once
# so in case of odd number of array the last elemnt wont be considered so i should 
# add a condition that checks for it

nums = list(map(int, input("Enter array of numbers: ").split()))

target = int(input("Enter taget number: "))

def findTarget(numbers, target):
        for i in range(len(numbers)):
            for j in range(i + 1, len(numbers)):
                  if numbers[i] + numbers[j] == target:
                        return [i, j]
    
        return []
                  
            
foundIndices = findTarget(nums, target)

print(f"Indices = {foundIndices}")



    
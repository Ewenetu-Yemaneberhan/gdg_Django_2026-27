# accepts a sentence from user
# splits it into word
# stores the words as keys in a dictionary 
# and their frequency as the values
# should i create two funcitons?
# do i use one for loop to check the frequency of the words within the sentence
# and for storing it into a dictionart?


dictionary = {}

sentence = input("Enter a sentence: ").split()

def enterDict(list):
    for i in range(len(list)):
        counter = 1
        for j in range(i+1, len(list)):
            if list[i] == list[j]:
                counter += 1
        if list[i] not in dictionary:
            dictionary[list[i]] = counter

    return dictionary

print(enterDict(sentence))

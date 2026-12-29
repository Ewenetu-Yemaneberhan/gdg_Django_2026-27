# have a dictionary with name as key and score as value
# accept name form user
# print score from user if it exists
# if its not there print not found using exception hadling
# 

scores = {"John": 85, "Sara": 92, "Fraol": 82}

def getScore(name, score):
    try:
        found = score[name]
        return f"Score: {found}"

    except KeyError:
        return f"Student not found"    

student = input("Enter studnet name: ")

print(getScore(student, scores))


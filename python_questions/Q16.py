# have an existing dictionary containing student names and their grade
# multiple sutdents can have the same grade
# create a new dictionary
# store the values of 'old' dictionary as the 'new' dicitonary keys
# check if there multiple keys of the old dictionary have the same value
# if there are then they should be in one list when coverted into values in the new dict


old_dict = {"John": "A", "Sara": "B", "Musa": "A"}



def reverseDict(grades):
    new_dict = {}
    for name, grade in grades.items():
        if grade in new_dict:
            new_dict[grade].append(name)

        else:
            new_dict[grade] = [name]

    return new_dict

print(reverseDict(old_dict))
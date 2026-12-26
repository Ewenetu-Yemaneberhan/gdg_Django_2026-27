grades = {"Alice": 85, "Bob": 90, "Charlie": 78, "Diana": 95}

def get_grade(student_name, grades_dict):
  
    return grades_dict[student_name]

try:
    student_name = input("Enter the student's name: ")
    grade = get_grade(student_name, grades)
    print(f"{student_name}'s grade is: {grade}")

except KeyError:
    print(f"Error: {student_name} is not in the grades dictionary.")
import os
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "log.txt")

print("You have sucessfully logged in.")

with open(file_path, "a") as file:
    file.write("This is a log entry.\n")


with open(file_path, "r") as file:
    content = file.read()
    print("Log content:", content)
# read a file and convert all text in it to upppercase
# display it back
# use exception handling for missing file errors
# 
# 

import os
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "message.txt")

try:
    with open(file_path, "r") as file:
        content = file.read()
        uppercase = content.upper()
        print(uppercase)

except FileNotFoundError:
    print("File not found")


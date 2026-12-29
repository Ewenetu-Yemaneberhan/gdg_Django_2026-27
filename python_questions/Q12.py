import os
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "numbers.txt")

numbers = []
total = 0

error = []

with open(file_path, "r") as file:
    for line in file:
        try:
            line = line.strip()
            line = int(line)
            numbers.append(line)

        except ValueError:
            error.append(line)
            

total = sum(numbers)

print(f"Sum = {total} (because \"{error}\" is skipped)")
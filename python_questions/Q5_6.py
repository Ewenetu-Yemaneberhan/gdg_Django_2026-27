import os
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "sales.txt")

numbers = []
total = 0

with open(file_path, "r") as file:
    for line in file:
        try:
            line = line.strip()
            line = int(line)
            numbers.append(line)

        except ValueError:
            print(f"Error: '{line}' is not a valid integer.")

total = sum(numbers)

print(f"Numbers: {numbers}")
print(f"Total: {total}")
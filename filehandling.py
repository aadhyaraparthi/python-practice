import os
import csv
import json

os.makedirs("student_data", exist_ok=True)

file_path = "student_data/student.txt"

with open(file_path, "w") as f:
    f.write("Ravi\n")
    f.write("CSE\n")
    f.writelines(["Python\n", "Java\n"])

with open(file_path, "r") as f:
    print("Read:", f.read())

with open(file_path, "r") as f:
    print("First Line:", f.readline())

with open(file_path, "r") as f:
    print("All Lines:", f.readlines())

with open(file_path, "a") as f:
    f.write("Cyber Security\n")

with open(file_path, "r+") as f:
    print("Before:", f.readline())
    f.seek(0)
    f.write("Priya\n")

with open(file_path, "r") as f:
    print("Position:", f.tell())
    f.read(5)
    print("New Position:", f.tell())
    f.seek(0)
    print("After Seek:", f.readline())

with open("student_data/data.bin", "wb") as f:
    f.write(b"Python Data")

with open("student_data/data.bin", "rb") as f:
    print("Binary:", f.read())

with open("student_data/students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Branch"])
    writer.writerow(["Ravi", "CSE"])
    writer.writerow(["Priya", "ECE"])

with open("student_data/students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print("CSV:", row)

data = {"name": "Ravi", "marks": 90}

with open("student_data/student.json", "w") as f:
    json.dump(data, f)

with open("student_data/student.json", "r") as f:
    result = json.load(f)
    print("JSON:", result)

print("Files:", os.listdir("student_data"))

try:
    with open("missing.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File Not Found")

f = open(file_path, "r")
print("Closed:", f.closed)
f.close()
print("Closed:", f.closed)

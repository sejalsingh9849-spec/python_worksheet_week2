#q8:File handling
with open("students.txt", "w") as file:
    file.write("Anil\n")
    file.write("Rahul\n")
    file.write("Sita\n")
    file.write("Kiran\n")
    file.write("Pooja\n")

with open("students.txt", "r") as file:
    names = file.readlines()

print("Student Names:")
for name in names:
    print(name.strip())

print("Total Students:", len(names))
#q7:Dictionary-Based Student Management System
students = {
    "Anil": {"Marks": 89, "Grade": "A"},
    "Rahul": {"Marks": 95, "Grade": "A+"},
    "Sita": {"Marks": 80, "Grade": "B"},
    "Kiran": {"Marks": 76, "Grade": "B"},
    "Pooja": {"Marks": 91, "Grade": "A"}
}

print("Student Details")
for name, details in students.items():
    print(name, details)

highest = max(students, key=lambda x: students[x]["Marks"])

print("\nTop Student:")
print(highest, students[highest])

students = []

# Store five student records
for i in range(5):
    print("\nEnter Student", i + 1, "Details")

    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    marks = int(input("Enter marks: "))

    student = {
        "name": name,
        "student_id": student_id,
        "marks": marks
    }

    students.append(student)

passed = 0
failed = 0

print("\n----- Student Grade Report -----")

for student in students:

    marks = student["marks"]

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "Fail"

    if marks >= 50:
        passed += 1
    else:
        failed += 1

    print("\nName:", student["name"])
    print("Student ID:", student["student_id"])
    print("Marks:", marks)
    print("Grade:", grade)

print("\n----- Final Summary -----")
print("Total Students:", len(students))
print("Passed Students:", passed)
print("Failed Students:", failed)

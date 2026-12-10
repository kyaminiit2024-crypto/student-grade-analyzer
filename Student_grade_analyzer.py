# Student Grade Analyzer Using Python

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"


students = []

print("===== STUDENT GRADE ANALYZER =====")

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details for Student", i + 1)

    name = input("Enter student name: ")

    marks = []
    for j in range(3):
        mark = float(input(f"Enter subject {j + 1} mark: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 3

    grade = calculate_grade(average)

    if average >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "status": status
    }

    students.append(student)


print("\n===== STUDENT PERFORMANCE REPORT =====")

for student in students:
    print("\nName:", student["name"])
    print("Marks:", student["marks"])
    print("Total:", student["total"])
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Result:", student["status"])
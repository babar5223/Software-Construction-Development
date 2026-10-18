"""ORIGINAL version: one function doing everything (before refactoring)."""


def process_student(name, marks):
    total = 0
    for m in marks:
        total = total + m
    avg = total / len(marks)
    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    elif avg >= 60:
        grade = "D"
    else:
        grade = "F"
    if avg >= 60:
        status = "Pass"
    else:
        status = "Fail"
    print("=" * 30)
    print("Student: " + name)
    print("Marks: " + str(marks))
    print("Total: " + str(total))
    print("Average: " + str(round(avg, 2)))
    print("Grade: " + grade)
    print("Status: " + status)
    print("=" * 30)


process_student("Ali", [85, 90, 78, 92, 88])
process_student("Sara", [55, 48, 62, 40, 58])

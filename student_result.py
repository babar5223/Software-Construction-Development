"""student_result.py - Refactored student result program.

Each function has one clear responsibility:
  * calculation  -> calculate_total, calculate_average
  * decision     -> determine_grade, determine_status
  * presentation -> build_report, display_report
  * coordination -> process_student, main
"""

PASS_MARK = 60
SEPARATOR = "=" * 30

# (minimum average, grade) checked from highest to lowest
GRADE_BOUNDARIES = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]
LOWEST_GRADE = "F"


# ---------- Calculation ----------
def calculate_total(marks):
    """Return the sum of all marks."""
    return sum(marks)


def calculate_average(marks):
    """Return the average of the marks (marks must not be empty)."""
    if not marks:
        raise ValueError("marks list must not be empty")
    return calculate_total(marks) / len(marks)


# ---------- Decision logic ----------
def determine_grade(average):
    """Return the letter grade for an average score."""
    for minimum, grade in GRADE_BOUNDARIES:
        if average >= minimum:
            return grade
    return LOWEST_GRADE


def determine_status(average):
    """Return 'Pass' or 'Fail' for an average score."""
    return "Pass" if average >= PASS_MARK else "Fail"


# ---------- Presentation ----------
def build_report(name, marks, total, average, grade, status):
    """Return the report as a formatted string (no printing here)."""
    lines = [
        SEPARATOR,
        f"Student: {name}",
        f"Marks: {marks}",
        f"Total: {total}",
        f"Average: {average:.2f}",
        f"Grade: {grade}",
        f"Status: {status}",
        SEPARATOR,
    ]
    return "\n".join(lines)


def display_report(report):
    """Print a report to the console."""
    print(report)


# ---------- Coordination ----------
def process_student(name, marks):
    """Compute a student's result and display it."""
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = determine_grade(average)
    status = determine_status(average)
    display_report(build_report(name, marks, total, average, grade, status))


def main():
    process_student("Ali", [85, 90, 78, 92, 88])
    process_student("Sara", [55, 48, 62, 40, 58])


if __name__ == "__main__":
    main()

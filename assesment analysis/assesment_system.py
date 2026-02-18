# ===============================================
# Student Internal Assessment Analysis System
# ===============================================

# This program analyzes student marks,
# calculates performance, and identifies
# students who need academic attention.

from statistics import mean

PASS_MARK = 40


# -----------------------------
# Sample Data (You can edit this)
# -----------------------------
students = [
    {"name": "Arun", "marks": {"Math": 78, "Science": 65, "English": 82}},
    {"name": "Divya", "marks": {"Math": 35, "Science": 42, "English": 30}},
    {"name": "Kumar", "marks": {"Math": 90, "Science": 88, "English": 91}},
    {"name": "Meena", "marks": {"Math": 60, "Science": 55, "English": 72}},
    {"name": "Rahul", "marks": {"Math": 25, "Science": 30, "English": 28}},
]


# -----------------------------
# Helper Function: Assign Grade
# -----------------------------
def assign_grade(average):
    if average >= 85:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Needs Improvement"


# -----------------------------
# Analyze Student Performance
# -----------------------------
def analyze_students(student_list):
    print("\n========== STUDENT PERFORMANCE REPORT ==========\n")

    subject_data = {}
    students_needing_help = []

    for student in student_list:
        name = student["name"]
        marks = student["marks"]
        scores = list(marks.values())

        total_marks = sum(scores)
        average_marks = total_marks / len(scores)
        grade = assign_grade(average_marks)

        # Store subject-wise data
        for subject, score in marks.items():
            if subject not in subject_data:
                subject_data[subject] = []
            subject_data[subject].append(score)

        # Check if student needs attention
        if average_marks < PASS_MARK or any(score < PASS_MARK for score in scores):
            students_needing_help.append(name)

        # Print individual student summary
        print(f"Student Name : {name}")
        print(f"Total Marks  : {total_marks}")
        print(f"Average      : {round(average_marks, 2)}")
        print(f"Grade        : {grade}")
        print("-" * 45)

    return subject_data, students_needing_help


# -----------------------------
# Subject Level Analysis
# -----------------------------
def analyze_subjects(subject_data):
    print("\n========== SUBJECT ANALYSIS ==========\n")

    for subject, scores in subject_data.items():
        print(f"Subject: {subject}")
        print(f"Class Average : {round(mean(scores), 2)}")
        print(f"Highest Mark  : {max(scores)}")
        print(f"Lowest Mark   : {min(scores)}")
        print(f"Failures      : {sum(1 for s in scores if s < PASS_MARK)}")
        print("-" * 45)


# -----------------------------
# Main Execution
# -----------------------------
def main():
    subject_data, weak_students = analyze_students(students)

    print("\nStudents Needing Attention:")
    if weak_students:
        for student in weak_students:
            print(f"- {student}")
    else:
        print("No students need attention.")

    analyze_subjects(subject_data)


# Run the program
if __name__ == "__main__":
    main()

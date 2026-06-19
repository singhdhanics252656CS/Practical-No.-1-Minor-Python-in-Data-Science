def student_marks_with_grades():
    students = {
        "Alice": 85,
        "Bob": 92,
        "Charlie": 78,
        "David": 88,
        "Eva": 95
    }

    print("Student Marks and Grades:")
    for name, marks in students.items():
        if marks >= 90:
            grade = "A"
        elif 75 <= marks <= 89:
            grade = "B"
        elif 50 <= marks <= 74:
            grade = "C"
        else:
            grade = "Fail"
        
        print(f"{name}: {marks} → Grade {grade}")

    average = sum(students.values()) / len(students)
    print(f"\nClass Average: {average:.2f}")

    top_student = max(students, key=students.get)
    print(f"Top Student: {top_student} with {students[top_student]} marks")

student_marks_with_grades()

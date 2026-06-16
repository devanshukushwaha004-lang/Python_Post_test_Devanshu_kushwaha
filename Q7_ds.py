students = {"Rahul", "Amit", "Priya", "Rahul", "Amit", "Sneha"}
print(students)

students.add("Karan")
students.add("Pooja")
print(students)

student_marks = {
    "Rahul": 85,
    "Amit": 45,
    "Priya": 68,
    "Sneha": 78
}

for name, marks in student_marks.items():
    if marks >= 75:
        print(name, "Distinction")
    elif marks >= 60:
        print(name, "Pass")
    else:
        print(name, "Fail")

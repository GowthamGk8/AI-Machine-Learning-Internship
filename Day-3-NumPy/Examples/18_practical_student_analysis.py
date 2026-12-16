'''
Topic: Student Marks Analysis Using NumPy

Real-world scenario: A teacher wants to analyze students' marks and identify:
- Total marks
- Average marks
- Highest and lowest marks
- Passed and failed students
- Students scoring above 80
- Grade classification

'''


# 18 - Practical Student Analysis Using NumPy

import numpy as np

# Student names
students = np.array([
    "Arun",
    "Bala",
    "Charan",
    "Divya",
    "Priya",
    "Kumar"
])

# Student marks
marks = np.array([85, 45, 92, 35, 76, 65])

print("STUDENT MARKS ANALYSIS")
print("----------------------")

# Display student details
print("Students:", students)
print("Marks:", marks)

# Total and average
print("\nTotal Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))

# Highest and lowest marks
highest_index = np.argmax(marks)
lowest_index = np.argmin(marks)

print("\nHighest Scorer:", students[highest_index])
print("Highest Marks:", marks[highest_index])

print("Lowest Scorer:", students[lowest_index])
print("Lowest Marks:", marks[lowest_index])

# Pass and fail
passed = marks >= 40

print("\nPassed Students:")
print(students[passed])

print("\nFailed Students:")
print(students[~passed])

# Students scoring above 80
top_students = marks > 80

print("\nStudents Scoring Above 80:")
print(students[top_students])

# Grade classification
grades = np.where(
    marks >= 80, "A",
    np.where(marks >= 60, "B",
             np.where(marks >= 40, "C", "F"))
)

print("\nStudent Grade Analysis:")

for name, mark, grade in zip(students, marks, grades):
    print(name, "-", mark, "-", grade)


'''
STUDENT MARKS ANALYSIS
----------------------
Students: ['Arun' 'Bala' 'Charan' 'Divya' 'Priya' 'Kumar']
Marks: [85 45 92 35 76 65]

Total Marks: 398
Average Marks: 66.33333333333333

Highest Scorer: Charan
Highest Marks: 92
Lowest Scorer: Divya
Lowest Marks: 35

Passed Students:
['Arun' 'Bala' 'Charan' 'Priya' 'Kumar']

Failed Students:
['Divya']

Students Scoring Above 80:
['Arun' 'Charan']

Student Grade Analysis:
Arun - 85 - A
Bala - 45 - C
Charan - 92 - A
Divya - 35 - F
Priya - 76 - B
Kumar - 65 - B

'''

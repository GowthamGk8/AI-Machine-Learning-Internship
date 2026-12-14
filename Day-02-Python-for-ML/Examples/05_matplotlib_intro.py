
# Day 2 - Matplotlib Introduction

import matplotlib.pyplot as plt

students = ["Arun", "Priya", "Kumar", "Divya", "Rahul"]
marks = [85, 90, 75, 88, 92]

plt.bar(students, marks)

plt.title("Student Performance")
plt.xlabel("Student Names")
plt.ylabel("Marks")

plt.show()

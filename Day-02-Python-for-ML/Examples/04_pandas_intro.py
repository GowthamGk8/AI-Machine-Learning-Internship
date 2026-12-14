
# Day 2 - Pandas Introduction

import pandas as pd

data = {
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Rahul"],
    "Age": [21, 20, 22, 21, 23],
    "Course": ["Python", "Java", "Python", "Java", "Python"],
    "Percentage": [85, 90, 75, 88, 92]
}

df = pd.DataFrame(data)

print("Student Dataset")
print(df)

print("\nFirst Three Records")
print(df.head(3))

print("\nStudent Names")
print(df["Name"])

print("\nAverage Percentage")
print(df["Percentage"].mean())

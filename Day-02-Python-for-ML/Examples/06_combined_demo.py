
# Day 2 - Combined ML Libraries Demo

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# NumPy
marks = np.array([85, 90, 75, 88, 92])

print("Average Marks:", np.mean(marks))

# Pandas
data = {
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Rahul"],
    "Marks": marks
}

df = pd.DataFrame(data)

print("\nStudent Dataset")
print(df)

# Matplotlib
plt.bar(df["Name"], df["Marks"])

plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()

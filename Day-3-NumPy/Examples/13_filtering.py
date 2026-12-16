'''
Topic: Filtering NumPy Arrays
- Definition: Filtering means selecting array elements based on a condition.
- Why? It helps us find specific information from large datasets.
Syntax:
     array[array > value]
'''


# 13 - Filtering Arrays

import numpy as np

marks = np.array([45, 78, 90, 35, 65, 88, 25])

print("All Marks:", marks)

# Find marks greater than 60
passed = marks[marks >= 40]

print("Passed Marks:", passed)

# Find marks above 70
high_marks = marks[marks > 70]

print("Marks Above 70:", high_marks)

# Find failed marks
failed = marks[marks < 40]

print("Failed Marks:", failed)

# Use multiple conditions
selected = marks[(marks >= 60) & (marks <= 90)]

print("Marks Between 60 and 90:", selected)



'''
All Marks: [45 78 90 35 65 88 25]
Passed Marks: [45 78 90 65 88]
Marks Above 70: [78 90 88]
Failed Marks: [35 25]
Marks Between 60 and 90: [78 90 65 88]


'''

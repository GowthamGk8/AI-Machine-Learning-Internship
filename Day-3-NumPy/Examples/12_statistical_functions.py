'''
Topic: Statistical Functions

Statistics helps us understand and analyze numerical data.
Function	Purpose
np.sum()	Total
np.mean()	Average
np.median()	Middle value
np.min()	Minimum
np.max()	Maximum
np.std()	Standard deviation
np.var()	Variance
np.argmax()	Index of maximum value
np.argmin()	Index of minimum value

'''

# 12 - Statistical Functions

import numpy as np

marks = np.array([75, 80, 65, 90, 85])

print("Student Marks:", marks)

print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Median Marks:", np.median(marks))
print("Minimum Marks:", np.min(marks))
print("Maximum Marks:", np.max(marks))
print("Standard Deviation:", np.std(marks))
print("Variance:", np.var(marks))

print("Highest Mark Index:", np.argmax(marks))
print("Lowest Mark Index:", np.argmin(marks))


'''
Student Marks: [75 80 65 90 85]
Total Marks: 395
Average Marks: 79.0
Median Marks: 80.0
Minimum Marks: 65
Maximum Marks: 90
Standard Deviation: 8.602325267042627
Variance: 74.0
Highest Mark Index: 3
Lowest Mark Index: 2

'''

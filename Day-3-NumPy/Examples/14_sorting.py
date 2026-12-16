'''
Topic: Sorting NumPy Arrays
- Definition: Sorting arranges array elements in ascending or descending order.
- Why? It helps organize data and identify highest or lowest values.

'''

# 14 - Sorting Arrays

import numpy as np

marks = np.array([80, 45, 90, 65, 30, 75])

print("Original Marks:", marks)

# Ascending order
ascending = np.sort(marks)

print("Ascending Order:", ascending)

# Descending order
descending = np.sort(marks)[::-1]

print("Descending Order:", descending)

# Sort 2D array
matrix = np.array([[30, 10, 20],
                   [60, 40, 50]])

print("Original Matrix:")
print(matrix)

print("Sorted Matrix:")
print(np.sort(matrix, axis=1))


'''
Original Marks: [80 45 90 65 30 75]
Ascending Order: [30 45 65 75 80 90]
Descending Order: [90 80 75 65 45 30]
Original Matrix:
[[30 10 20]
 [60 40 50]]
Sorted Matrix:
[[10 20 30]
 [40 50 60]]

'''

'''
Topic: Reshaping NumPy Arrays
- Definition: Reshaping changes the structure of an array without changing its data.
- Why? It helps organize data into rows and columns for analysis and machine learning.
- Important: The total number of elements must remain the same.

Syntax:
 array.reshape(rows, columns)

'''

# 08 - Reshaping Arrays

import numpy as np

numbers = np.array([10, 20, 30, 40, 50, 60])

print("Original Array:")
print(numbers)

# Convert 1D array into 2D array
matrix = numbers.reshape(2, 3)

print("2D Array:")
print(matrix)

# Convert 2D array into 3D array
three_d = numbers.reshape(2, 1, 3)

print("3D Array:")
print(three_d)

# Convert array into one dimension
flat = matrix.flatten()

print("Flattened Array:")
print(flat)


'''
Original Array:
[10 20 30 40 50 60]
2D Array:
[[10 20 30]
 [40 50 60]]
3D Array:
[[[10 20 30]]

 [[40 50 60]]]
Flattened Array:
[10 20 30 40 50 60]


'''

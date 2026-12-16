'''
Topic: NumPy Broadcasting
- Definition: Broadcasting allows NumPy to perform operations between arrays of compatible shapes.
- Why? We can perform calculations without manually repeating values.


'''


# 10 - NumPy Broadcasting

import numpy as np

# Add one value to every element
marks = np.array([60, 70, 80, 90])

print("Original Marks:", marks)
print("Added 5 Marks:", marks + 5)

# Multiply every element
print("Double Marks:", marks * 2)

# 2D broadcasting
matrix = np.array([[10, 20, 30],
                   [40, 50, 60]])

extra = np.array([1, 2, 3])

print("Original Matrix:")
print(matrix)

print("After Broadcasting:")
print(matrix + extra)

'''
Original Marks: [60 70 80 90]
Added 5 Marks: [65 75 85 95]
Double Marks: [120 140 160 180]
Original Matrix:
[[10 20 30]
 [40 50 60]]
After Broadcasting:
[[11 22 33]
 [41 52 63]]

'''

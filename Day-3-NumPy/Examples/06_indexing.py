'''
Topic: Array Indexing

Definition: Indexing is used to access individual elements from an array.

Remember: Python indexing starts from 0.

'''


# 06 - Array Indexing

import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("Complete Array:", numbers)

print("First Element:", numbers[0])
print("Third Element:", numbers[2])
print("Last Element:", numbers[-1])

# Two-dimensional indexing
matrix = np.array([[10, 20, 30],
                   [40, 50, 60]])

print("First Row, Second Column:", matrix[0, 1])
print("Second Row, Third Column:", matrix[1, 2])


'''
Complete Array: [10 20 30 40 50]
First Element: 10
Third Element: 30
Last Element: 50
First Row, Second Column: 20
Second Row, Third Column: 60

'''

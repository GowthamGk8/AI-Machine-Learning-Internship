'''
Topic: Joining and Splitting Arrays
- Joining: Combines two or more arrays.
- Splitting: Divides an array into multiple arrays.

Important functions:
Function	Purpose
np.concatenate()	Join arrays
np.vstack()	Join vertically
np.hstack()	Join horizontally
np.split()	Split into equal sections

'''

# 17 - Joining and Splitting Arrays

import numpy as np

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

print("Array A:", a)
print("Array B:", b)

# Joining arrays
joined = np.concatenate((a, b))
print("Concatenated:", joined)

# Horizontal joining
horizontal = np.hstack((a, b))
print("Horizontal Join:", horizontal)

# Vertical joining
vertical = np.vstack((a, b))
print("Vertical Join:")
print(vertical)

# Splitting array
numbers = np.array([10, 20, 30, 40, 50, 60])

parts = np.split(numbers, 3)

print("Split Arrays:")
for part in parts:
    print(part)


'''
Array A: [10 20 30]
Array B: [40 50 60]
Concatenated: [10 20 30 40 50 60]
Horizontal Join: [10 20 30 40 50 60]
Vertical Join:
[[10 20 30]
 [40 50 60]]
Split Arrays:
[10 20]
[30 40]
[50 60]

'''

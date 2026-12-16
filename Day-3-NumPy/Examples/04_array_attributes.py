'''
Topic: Array Attributes

Attributes provide information about an array.
Attribute	Meaning
ndim - Number of dimensions
shape - Rows and columns
size - Total number of elements
dtype - Data type
itemsize - Memory size of one element in bytes


'''

# 04 - Array Attributes

import numpy as np

data = np.array([[10, 20, 30],
                 [40, 50, 60]])

print("Array:")
print(data)

print("Dimensions:", data.ndim)
print("Shape:", data.shape)
print("Total Elements:", data.size)
print("Data Type:", data.dtype)
print("Item Size:", data.itemsize, "bytes")


'''
Dimensions: 2
Shape: (2, 3)
Total Elements: 6
Data Type: int64
Item Size: 8 bytes

Note: dtype and itemsize depend on your computer and NumPy version.
'''

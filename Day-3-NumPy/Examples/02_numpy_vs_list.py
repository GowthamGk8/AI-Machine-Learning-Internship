'''
Topic: Python List vs NumPy Array

- List: Built-in Python collection that can store different data types.
- NumPy array: Collection designed for numerical operations, generally stores elements of the same data type.

Syntax:

list_name = [values]
array_name = np.array([values])

'''

# 02 - NumPy Array vs Python List

import numpy as np

# Python List
python_list = [10, 20, 30, 40]

# NumPy Array
numpy_array = np.array([10, 20, 30, 40])

print("Python List:", python_list)
print("NumPy Array:", numpy_array)

# List repetition
print("List * 2:", python_list * 2)

# NumPy element-wise multiplication
print("Array * 2:", numpy_array * 2)

# Adding two arrays
print("Array Addition:", numpy_array + numpy_array)



'''

Python List: [10, 20, 30, 40]
NumPy Array: [10 20 30 40]
List * 2: [10, 20, 30, 40, 10, 20, 30, 40]
Array * 2: [20 40 60 80]
Array Addition: [20 40 60 80]

'''

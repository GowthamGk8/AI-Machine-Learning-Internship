'''
Topic: Array Slicing

Definition: Slicing is used to access a specific range of array elements.

Syntax:

array[start:stop:step]

'''


# 07 - Array Slicing

import numpy as np

numbers = np.array([10, 20, 30, 40, 50, 60])

print("Original:", numbers)

print("First Three:", numbers[0:3])
print("Middle Elements:", numbers[2:5])
print("From Index 2:", numbers[2:])
print("First Four:", numbers[:4])
print("Every Second Element:", numbers[::2])
print("Reverse Array:", numbers[::-1])


'''
Original: [10 20 30 40 50 60]
First Three: [10 20 30]
Middle Elements: [30 40 50]
From Index 2: [30 40 50 60]
First Four: [10 20 30 40]
Every Second Element: [10 30 50]
Reverse Array: [60 50 40 30 20 10]

'''

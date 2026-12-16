'''
Topic: Creating NumPy Arrays

Important functions:
Function	Purpose
np.array()  -	Create an array
np.zeros()	- Create an array filled with zeros
np.ones()	- Create an array filled with ones
np.arange()	- Create a sequence with a step
np.linspace() - Create evenly spaced values
np.full() - Fill an array with a specified value
np.eye() - Create an identity matrix

'''

# 03 - Array Creation

import numpy as np

a = np.array([10, 20, 30])
print("Array:", a)

b = np.zeros(5)
print("Zeros:", b)

c = np.ones(5)
print("Ones:", c)

d = np.arange(1, 11, 2)
print("Arange:", d)

e = np.linspace(0, 10, 5)
print("Linspace:", e)

f = np.full(5, 100)
print("Full:", f)

g = np.eye(3)
print("Identity Matrix:")
print(g)

'''
Array: [10 20 30]
Zeros: [0. 0. 0. 0. 0.]
Ones: [1. 1. 1. 1. 1.]
Arange: [1 3 5 7 9]
Linspace: [ 0.   2.5  5.   7.5 10. ]
Full: [100 100 100 100 100]
Identity Matrix:
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
 
'''

'''
Topic: Arithmetic Operations

NumPy supports element-wise arithmetic operations.
Operator	Operation
+	Addition
-	Subtraction
*	Multiplication
/	Division
**	Power
%	Modulus

'''


# 09 - Array Operations

import numpy as np

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print("Array A:", a)
print("Array B:", b)

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Power:", a ** 2)
print("Modulus:", a % b)

# Comparison operations
print("Greater than 15:", a > 15)
print("Equal to 20:", a == 20)


'''
Array A: [10 20 30]
Array B: [2 4 5]
Addition: [12 24 35]
Subtraction: [ 8 16 25]
Multiplication: [ 20  80 150]
Division: [5. 5. 6.]
Power: [100 400 900]
Modulus: [0 0 0]
Greater than 15: [False  True  True]
Equal to 20: [False  True False]


'''

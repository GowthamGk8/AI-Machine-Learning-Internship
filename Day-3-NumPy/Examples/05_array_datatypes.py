'''
Topic: NumPy Data Types

Common data types:
- int32, int64 – Integer numbers
- float32, float64 – Decimal numbers
- bool – True or False
- str_ – Text values

'''

# 05 - NumPy Data Types

import numpy as np

numbers = np.array([10, 20, 30], dtype=np.int32)
prices = np.array([10.5, 20.5, 30.5], dtype=np.float64)
values = np.array([True, False, True])

print("Integer Array:", numbers)
print("Integer Type:", numbers.dtype)

print("Float Array:", prices)
print("Float Type:", prices.dtype)

print("Boolean Array:", values)
print("Boolean Type:", values.dtype)

# Type conversion
converted = numbers.astype(float)

print("Converted Array:", converted)
print("Converted Type:", converted.dtype)


'''
Integer Array: [10 20 30]
Integer Type: int32
Float Array: [10.5 20.5 30.5]
Float Type: float64
Boolean Array: [ True False  True]
Boolean Type: bool
Converted Array: [10. 20. 30.]
Converted Type: float64

'''

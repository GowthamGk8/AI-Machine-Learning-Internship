'''
Topic: Mathematical Functions

NumPy provides built-in mathematical functions.
Function	Purpose
np.sqrt()	Square root
np.square()	Square
np.abs()	Absolute value
np.round()	Round values
np.exp()	Exponential
np.log()	Natural logarithm
np.sin()	Sine
np.cos()	Cosine

'''

# 11 - Mathematical Functions

import numpy as np

numbers = np.array([4, 9, 16, 25])

print("Numbers:", numbers)

print("Square Root:", np.sqrt(numbers))
print("Square:", np.square(numbers))
print("Absolute Values:", np.abs([-10, -20, 30]))

decimal_numbers = np.array([10.456, 20.678, 30.123])

print("Rounded Values:", np.round(decimal_numbers, 2))

print("Exponential:", np.exp([1, 2]))
print("Natural Log:", np.log([1, np.e]))

print("Sine of 0:", np.sin(0))
print("Cosine of 0:", np.cos(0))


'''
Numbers: [ 4  9 16 25]
Square Root: [2. 3. 4. 5.]
Square: [ 16  81 256 625]
Absolute Values: [10 20 30]
Rounded Values: [10.46 20.68 30.12]
Exponential: [2.71828183 7.3890561 ]
Natural Log: [0. 1.]
Sine of 0: 0.0
Cosine of 0: 1.0

'''

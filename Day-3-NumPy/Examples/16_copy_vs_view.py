'''
Topic: Copy vs View
- Copy: Creates a separate array. Changes to the original do not affect the copy.
- View: Creates another way to access the same underlying data. Changes may affect both arrays.

'''


# 16 - Copy vs View

import numpy as np

# Copy example
original = np.array([10, 20, 30, 40])

copied = original.copy()

original[0] = 100

print("Original Array:", original)
print("Copied Array:", copied)

# View example
original2 = np.array([10, 20, 30, 40])

viewed = original2.view()

original2[0] = 100

print("Original 2:", original2)
print("Viewed Array:", viewed)

# Check whether arrays share memory
print("Copy Shares Memory:", np.shares_memory(original, copied))
print("View Shares Memory:", np.shares_memory(original2, viewed))

'''
Original Array: [100  20  30  40]
Copied Array: [10 20 30 40]
Original 2: [100  20  30  40]
Viewed Array: [100  20  30  40]
Copy Shares Memory: False
View Shares Memory: True

'''

'''
Topic: Random Number Generation
- Definition: Random functions generate values based on random selection.
- Why? Useful for sample data, testing, simulations and machine learning practice.

'''

# 15 - Random Functions

import numpy as np

# Generate one random decimal between 0 and 1
print("Random Decimal:", np.random.rand())

# Generate random integers from 1 to 9
print("Random Integer:", np.random.randint(1, 10))

# Generate five random integers
print("Five Random Numbers:", np.random.randint(1, 100, 5))

# Generate a 2D random array
print("Random Matrix:")
print(np.random.randint(1, 50, (2, 3)))

# Generate random decimal values
print("Random Values:")
print(np.random.random(4))

# Set seed for repeatable results
np.random.seed(10)
print("Seeded Values:", np.random.randint(1, 100, 5))

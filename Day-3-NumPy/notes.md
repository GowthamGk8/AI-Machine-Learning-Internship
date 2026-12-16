
# Day 03 – NumPy Complete Notes

## 1. Introduction to NumPy

**Definition:**
NumPy stands for Numerical Python. It is a Python library used for numerical calculations and array operations.

**Why NumPy?**
- Faster numerical calculations.
- Handles large datasets.
- Supports multidimensional arrays.
- Provides mathematical functions.
- Used in Data Science and Machine Learning.

**Installation:**
```bash
pip install numpy
```

**Import:**
```python
import numpy as np
```

## 2. NumPy vs Python List

**Definition:**
A Python list stores multiple elements. A NumPy array stores elements in an efficient numerical structure.

**Why?**
NumPy is useful for performing mathematical operations on large numerical datasets.

**Syntax:**
```python
list1 = [10, 20, 30]
arr = np.array([10, 20, 30])
```

**Example:**
```python
import numpy as np

list1 = [10, 20, 30]
arr = np.array([10, 20, 30])

print(arr * 2)
```

**Output:**
```text
[20 40 60]
```

## 3. Array Creation

**Definition:**
An array is a collection of elements stored in a structured format.

**Why?**
To store and process numerical data efficiently.

**Syntax:**
```python
np.array([10, 20, 30])
```

**Example:**
```python
arr = np.array([10, 20, 30])
print(arr)
```

**Output:**
```text
[10 20 30]
```

### Types of Arrays

**1D Array:**
```python
a = np.array([10, 20, 30])
```

**2D Array:**
```python
a = np.array([[10, 20], [30, 40]])
```

**3D Array:**
```python
a = np.array([[[10, 20], [30, 40]]])
```

### Array Creation Functions

```python
np.zeros(5)
np.ones(5)
np.full(5, 100)
np.arange(1, 11)
np.linspace(1, 10, 5)
np.eye(3)
```

## 4. Array Attributes

**Definition:**
Attributes provide information about a NumPy array.

**Why?**
To understand array dimensions, size and data types.

**Syntax:**
```python
arr.ndim
arr.shape
arr.size
arr.dtype
arr.itemsize
```

**Example:**
```python
arr = np.array([[10, 20, 30], [40, 50, 60]])

print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
```

## 5. Array Data Types

**Definition:**
Data types specify what type of values an array stores.

**Why?**
To manage numerical data accurately and efficiently.

**Syntax:**
```python
np.array([10, 20, 30], dtype=int)
```

**Example:**
```python
arr = np.array([10, 20, 30], dtype=float)
print(arr)
print(arr.dtype)
```

## 6. Indexing

**Definition:**
Indexing is accessing a particular element using its position.

**Why?**
To retrieve individual values from an array.

**Syntax:**
```python
arr[index]
```

**Example:**
```python
arr = np.array([10, 20, 30, 40])

print(arr[0])
print(arr[2])
print(arr[-1])
```

## 7. Slicing

**Definition:**
Slicing means extracting a selected range of elements.

**Why?**
To retrieve only the required data.

**Syntax:**
```python
arr[start:stop:step]
```

**Example:**
```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4])
print(arr[:3])
print(arr[::2])
```

## 8. Reshaping

**Definition:**
Reshaping changes the dimensions of an array without changing its elements.

**Why?**
To convert data into the required rows and columns.

**Syntax:**
```python
arr.reshape(rows, columns)
```

**Example:**
```python
arr = np.arange(1, 7)

print(arr.reshape(2, 3))
```

## 9. Array Operations

**Definition:**
Array operations perform mathematical calculations on arrays.

**Why?**
To perform calculations on multiple values easily.

**Syntax:**
```python
a + b
a - b
a * b
a / b
```

**Example:**
```python
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a * b)
```

## 10. Broadcasting

**Definition:**
Broadcasting allows NumPy to perform operations between compatible arrays of different shapes.

**Why?**
To apply one value or compatible array across multiple elements without manually repeating it.

**Syntax:**
```python
arr + value
```

**Example:**
```python
arr = np.array([10, 20, 30])

print(arr + 5)
```

## 11. Mathematical Functions

**Definition:**
Mathematical functions perform calculations on array elements.

**Why?**
To calculate totals, square roots and other mathematical values.

**Syntax:**
```python
np.sum(arr)
np.sqrt(arr)
np.square(arr)
```

**Example:**
```python
arr = np.array([10, 20, 30])

print(np.sum(arr))
print(np.sqrt(arr))
print(np.square(arr))
```

## 12. Statistical Functions

**Definition:**
Statistical functions summarize numerical data.

**Why?**
To understand average, middle value and variation in data.

**Syntax:**
```python
np.mean(arr)
np.median(arr)
np.std(arr)
np.var(arr)
np.min(arr)
np.max(arr)
```

**Example:**
```python
marks = np.array([70, 80, 90, 60, 100])

print(np.mean(marks))
print(np.median(marks))
print(np.max(marks))
print(np.min(marks))
```

## 13. Filtering

**Definition:**
Filtering selects elements based on a condition.

**Why?**
To select students who passed or achieved a required percentage.

**Syntax:**
```python
arr[arr > value]
```

**Example:**
```python
marks = np.array([35, 80, 45, 90, 25])

print(marks[marks >= 40])
```

## 14. Sorting

**Definition:**
Sorting arranges array elements in ascending or descending order.

**Why?**
To organize data and identify highest or lowest values.

**Syntax:**
```python
np.sort(arr)
```

**Example:**
```python
arr = np.array([50, 20, 90, 10, 70])

print(np.sort(arr))
print(np.sort(arr)[::-1])
```

## 15. Random Functions

**Definition:**
Random functions generate randomly selected numbers or values.

**Why?**
Useful for sample data generation and simulations.

**Syntax:**
```python
np.random.randint(start, end, size)
```

**Example:**
```python
print(np.random.randint(1, 100, 5))
```

## 16. Copy vs View

**Definition:**
Copy creates an independent array. View creates a new array object that shares the original array's data.

**Why?**
To understand how changes affect original data.

**Example:**
```python
arr = np.array([10, 20, 30])

copy_arr = arr.copy()
view_arr = arr.view()

copy_arr[0] = 100
view_arr[1] = 200

print(arr)
```

## 17. Joining and Splitting

**Definition:**
Joining combines arrays. Splitting divides an array into multiple arrays.

**Why?**
To combine or separate datasets.

**Example:**
```python
a = np.array([10, 20])
b = np.array([30, 40])

print(np.concatenate((a, b)))

arr = np.array([10, 20, 30, 40])
print(np.split(arr, 2))
```

## 18. Real-Time Student Performance Analysis

**Definition:**
Using NumPy functions to analyze student marks and attendance.

**Why?**
To understand how numerical libraries are used in real-world data analysis.

**Example:**
```python
marks = np.array([75, 80, 65, 90, 85])

print("Total:", np.sum(marks))
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
print("Passed:", marks[marks >= 40])
```

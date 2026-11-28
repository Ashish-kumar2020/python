# Numpy - NumPy stands for Numerical Python. It's a Python library designed for efficient numerical computation, especially with multidimensional arrays.
# How does Numpy work?
# numbers = np.array([10, 20, 30, 40])
# NumPy creates an array object that stores numerical stores numerical data in structured, typically contiguous memory buffer. Unlike a regual Python list, which stores references to Python objects, a Numpy array generally stores elements of a common data type. This allows Numpy to perform operation efficiently using optimized compiled code rather than executing a Python loop for every element.


# Python list vs NumPy array
import numpy as np
import torch


# Python List
numbers = [10,20,30]
print(numbers * 2)

# Output -> [10,20,30,10,20,30] -> Here list gets repeated twice

# NumpPy Array:
numbers = np.array([10,20,30])
print(numbers * 2)
# Output -> [20,40,60] -> Every element is multipled by 2


# dtype -> it tells the data type of elements stored in a NumPy array
# Why does this matter in AI?
# Neural networks perform mathematical calculations using numerical data. The choice of data type affects memory usage, numerical precision, and computational performance.

num = [10,20,30,40]

# Convert it into a NumPy array
arr = np.array(num)
print("Array:", arr)
print("Type:", type(arr))
print("Data type:", arr.dtype)

# Perform vectorized operations
print("Multiply by 2:", arr * 2)
print("Add 5:", arr + 5)
print("Square:", arr ** 2)

a = np.array([2, 4, 6, 8])

print(a + 10)
print(a * 3)
print(a ** 2)
print(a / 2)


arr = np.array([10, 20, 30, 40,40])

print(arr.ndim) #it tells the dimension
print(arr.shape) # it tells the number of elements

#2D Matrix
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr.ndim)
print(arr.shape)

# 3D Array - it is a collection of 2D matrices
arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(arr.ndim) # 3 
print(arr.shape) # (2,2,2)

# Why are dimensions imporatnt in AI?
# A image can be represented as 2D array = height * width
# A color image typically has three channels -> height * width * channels

# Shape vs Size vs ndim
# Shape - Size aling each axis
#ndim - Number of axes
# size - Total number of elements
a = np.array([10, 20, 30, 40])

b = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

c = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print(a.ndim, a.shape, a.size)
print(b.ndim, b.shape, b.size)
print(c.ndim, c.shape, c.size)

# NumPy Indexing, Slicing and Reshaping

#Indexing means accessing a specific element using its position.
arr = np.array([10, 20, 30, 40, 50])

print(arr[0])  # 10
print(arr[2])  # 30
print(arr[-1]) # 50

# indexing in 2d Array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr[0, 0])  # 10
print(arr[0, 2])  # 30
print(arr[1, 1])  # 50

# Slicing - Slicing allows us to extract multiple elements.
# array[start:stop:step]
# Note - The stop index is excluded.

arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4]) # [20 30 40]

#Reshaping changes the arrangement of elements without changing the total number of elements.
arr = np.array([1, 2, 3, 4, 5, 6])

reshaped = arr.reshape(2, 3)

print(reshaped)
# [[1 2 3]
#  [4 5 6]]


arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[0:2, 2])



# Tensor - A Tensor is PyTorch's multidimensional data structure. It can represent everythingh from a single number to a batch of images.
# 0D tensor
a = torch.tensor(10)

# 1D tesnor
b = torch.tensor([10,20,30])

# 2D tensor
c = torch.tensor([
    [10,20,30],[40,50,60]
])

# 3D tensor
d = torch.tensor([
    [[1,2],[3,4]],
    [[5,6], [7,8]]
])

print(a.ndim)  # 0
print(b.ndim)  # 1
print(c.ndim)  # 2
print(d.ndim)  # 3
print(d.shape)

print(torch.backends.mps.is_available())
print(torch.backends.mps.is_built())
#how to access elements of an array using indexing and slicing

import numpy as np

arr = np.array([1,2,3])
print(arr[0])
print(arr[-1]) #accessing last element
arr2d = np.array([[1,2,3],[4,5,6]])
print(arr2d[1,2]) #accessing element at 0th row and 1st column
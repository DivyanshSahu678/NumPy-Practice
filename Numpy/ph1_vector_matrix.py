#vector
import numpy as np

vec = np.array((1,2,3))
print(vec )

matrix = np.array([
    [1,2,3],[4,5,6]])

print(matrix)

tensor = np.array([[[1,2],[3,4]],
                   [[5,6],[7,8]]])

print(tensor)

#array properties

arr = np.array([[1,2,3],
                [4,5,6]])

print(arr.shape)
print(arr.ndim)
print(arr.size)
print(arr.dtype)

#Array reshaping 

arr = np.arange(12)
print(arr)

reshape = arr.reshape(3,4)
print(reshape)

flattened = reshape.flatten()
print(flattened)

#returns few instead of copy
raveled = reshape.ravel()
print(raveled)

#transpose 

transpose = reshape.T
print(transpose)
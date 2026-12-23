#flattening array used to convert multi dim array into one d array

#ravel() view of original array
#flatten() returns copy of original array

import numpy as np

arr = np.array([[1,2,3],[4,5,6]])
print(arr.flatten())
print(arr.ravel())
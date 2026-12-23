#reshape array

import numpy as np

arr = np.array([[1,2,3],[4,5,6]])
arr1 = np.array([1,2,3,4,5,6])
new_arr1 = arr1.reshape(2,3)
new_arr = arr.reshape(3,2 )
print(new_arr)
print(new_arr1)
## Numpy array and basics

import numpy as np

#creating numpy array
arr = np.array([1,2,3,4,5])
print(arr)

#2D array 

arr2 = np.array([[1,2,3],[4,5,6]])
print(arr2)

#list vs numpy

py_list=[1,2,3,4,5]
print(py_list*2)

np_arr = np.array([1,2,3])
print(np_arr*2)

#creating array from scratch 

zeros = np.zeros((2,3))
print(zeros)

ones = np.ones((3,2))
print(ones)

full = np.full((3,3),7)
print(full)

random = np.random.random((2,3))
print(random)

sequence = np.arange (0,10,2) #start,stop,step
print(sequence)
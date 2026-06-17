# one-d array
import numpy as np
arr = np.array([1,2,3,4,5])
print(arr)

# 2-d array
arr = ([[1,2,3],
        [4,5,6],
        [7,8,9]])
print(arr)

#default value array 
zeros_array = np.zeros(3)
print(zeros_array)

#ones array
ones_array = np.ones((2,3))
print(ones_array)

#full(shape,value)
filled_array =np.full((2,2),7)
print(filled_array)

#arrange call
arr = np.arange(1,10,2)
print(arr)

#identity matrix
identity_matrix = np.eye(3)
print(identity_matrix)
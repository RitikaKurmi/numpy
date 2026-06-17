
import numpy as np

"""arr  = np.array([[1,2,3,4],[5,6,7,8]])
print(arr.shape)
print(arr.size) #total number of elememnts in array
print(arr.ndim)"""


arr_1d = np.array([1,2,3,4,5])
arr_2d = np.array([[1,2,3],[4,5,6],[7,8,9]])
arr_3d = np.array([[[1,2,3],[4,5,6],[7,8,9]]])

print(arr_1d.shape)
print(arr_1d.size)
print(arr_1d.ndim)
print(arr_2d.shape)
print(arr_2d.size)
print(arr_2d.ndim)
print(arr_3d.shape)
print(arr_3d.size)
print(arr_3d.ndim)
import numpy as np
arr1= np.array([1,2,3])
arr2 = np.array([4,5,6])
print(arr1+arr2)


#missing value ko find kaise karege

arr1 = np.array([1,np.nan,2,np.nan,5,6,7,np.nan])
print(np.isnan(arr1))
print(np.nan_to_num(arr1,nan=20))
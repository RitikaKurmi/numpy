


import numpy as np
#element insert
arr = np.array([1,2,3,4,4])
newarray = np.insert(arr,1,200)
print(newarray)

#insert in 2-d array
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
newarray = np.insert(arr,1,[10,11,12],axis=0)
print(newarray)


# append karna
arr = np.array([1,2,3])
newarray = np.append(arr,[6,7,8])
print(newarray)

#concate karna
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
new_array = np.concatenate((arr1,arr2))
print(new_array)

# delete karna 
arr1 = np.array([1,2,3,4,5,6])
newarray = np.delete(arr1,0)
print(newarray)
   



#delete 2d array 
arr_2d = np.array([[1,2,3],[4,5,6]])
new_arr_2d = np.delete(arr_2d,0,axis=0)
print(new_arr_2d)
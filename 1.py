import numpy as np
#to check shape
arr_2d=np.array([[2,3,4],[5,6,7]])
print(arr_2d.shape)

#to check size
print(arr_2d.size)
 
 #to check no.of dimensions
arr_1d=np.array([1,3,4])
ar_2d=np.array([[1,3,4],[3,4,5]])
arr_3d=np.array([[[1,3,4],[4,5,6],[6,7,8]]])
print(arr_1d.ndim)
print(ar_2d.ndim)
print(arr_3d.ndim)

#dtype datatype of elements
arr=np.array([10,30,67.5])
print(arr.dtype)

#to convert one datatype into another
arr1=np.array([1.2,3.3])
print(arr1.dtype)
int_arr1=arr1.astype(int)
print(int_arr1)
print(int_arr1.dtype)
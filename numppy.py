import numpy as np
arr = np.zeros([2,3]) # prints an array of zeros and 2, 3 represents the no of rows and columns
#print(arr)
ar = np.arange(1,11,3) #gives an array of numbers between 0 and 11 and 3 steps
print(ar)
array = np.linspace(0,4,5) #gives an 5 evenly numbers from 0 to 4 
print(array)
aray = np.logspace(1,3,3)
#print(aray)
list = [1,2,4]
#print(np.ndim(list))
ones = np.ones([2,2],dtype=int)
print(ones)
#print(np.full([2,3],3))
print(np.random.rand(5))
new = np.random.randint(1,10,[2,3])#random int values in btn 1 and 10 and 2 by 3 array
print(new)

arrays = np.array([1,2,3,4,5,6])
print(arrays)
print(arrays.dtype) #checks the data type 
float_arr = arrays.astype(float) #type casting using the astype method 
print(float_arr)
print(arrays.astype(np.float64))
new = np.array([[1,2,3],[3,4,5]])
print(new)
print(new.shape)

#array reshaping 
old = np.array([1,2,3,4,5,6])
new_arr = old.reshape(2,3) #converts the initial arr to 2 by 3 array
print(new_arr)
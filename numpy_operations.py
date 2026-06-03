import numpy as np
a = np.array([1,2,3,4])
b = np.array([4,5,6,7])
#print(a+b)
#print(b-a)
#print(b//a)
#print(a*b)
#print(a%b)
 #universal functions
arr = np.array([1,4,9,16,25])
print(np.sqrt(arr))
print(np.exp(1)) #exponential of 1
print(np.sin(90))

array = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(array[0:2] [:])
for x in np.nditer(array):
    print(x, end=' ')
    
for x , y in np.ndenumerate(array):
    print(x,y)
c = np.array([1,2,9])
d = np.array([3,4,7])
combine = np.concatenate((c,d))
print(combine)
result = np.where(d<5,'Low','High')
print(result)
array1 = np.array([[1,2,4,5,6]])
print(np.ndim(array1))
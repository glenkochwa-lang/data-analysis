import numpy as np
a = np.array([1,2,3])
b = np.array([[2], [3]])
#print(np.shape(b))
c = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

#print(c[0])
#print(c[1,2]) #second row last column
#print(c[0:2,0:2]) #slicing first two rows and first two columns 
#print(c[0:2]) #prints first two rows
#print(c[[0,1]])
#print(c[[0,2]])
d = np.array([[5,2,7],
             [1,9,3],
             [2,7,6]
             ])
sort = np.sort(d) #sorts the elements in the row but original array is not sorted
#print(sort)
#print(d)
d.sort() # Original array is also sorted
print(d)

import numpy as np
# *************level1***************
# create array (1-d)
# arr = np.array([1,2,3,4])


#create array (2-d)
# arr_2d = np.array([[1,2,3],[4,5,6]])


#create 3x3 matrix with all 0's
# print(np.zeros((3,3)))


#create 4x5 matrix with all 1's
# print(np.ones((4,5)))


#create 2x3 matrix with all 7's
# print(np.full((2,3),7))


#create 1d array from 1 to 10 with the steps of 2
# arr = np.arange(1,10,2)


#create identity matrix
# print(np.eye(3))

# ***************level2*************

#some operations and properties:---------

# shape of array
# print(arr.shape)

#size of array
# print(arr.size)

#no of dimension of array
# print(arr.ndim)

#data type of elements
# print(arr.dtype)


#change datatype
# arr.astype(int)


#print(arr+5)  //it will add 5 in all the elements of arr
#print(arr*5) //it will multiply 5 in all the elements of array


#**********level3************

#some aggregation functions:-

#sum of array
# np.sum(arr)

#mean of array
#np.mean(arr)

#median of array
# np.median(arr)

#standard deviation of array
#np.std(arr)

#variance of array
#np.var(arr)

#min and max of array
#np.min(arr)  ///// np.max(arr)

#idx of max and min val
#np.argmin(arr) ///// np,argmax(arr)



#************level4****************
  # indexing and slicing:------------
# arr[0]
#arr[-1] last element
# arr[start:stop:steps]
# arr[::-1] reverse the array



# fancy indexing:--------- selecting multiple elements at once.

# arr  = np.array([1,2,3,4,5])
# print(arr[[0,2,3]])  o/p = 1,3,4
# print(arr[arr>5]) op = all elements greater than 5.

# Reshaping and manipultaion:--------- 


# reshapee_arr = arr.reshape(2,3)
# flattening array:-
# arr = np.array([[1,2,3],[4,5,6]])
#print(arr.flatten()) 
#print(arr.ravel())
# 

# insert element:-
#array = np.array([12,3,4,4.6])
#np.inser(array,index,value,axis=None)
# axis = 0 (row-wise)
# axis = 1 (col-wise)
# append:- add at the end.
#np.append(arr,[4,5,6])
#np.concatenate((arr1,arr2),axis = 0/1)  :---- add two arrays.
#REMOVING elememnt from array:-------
#np.delete(array,idx,axis=none)
#np.delete(arr,0)
#delete in 2d
#np.delete(arr2d,1,axis=0)


#**************level5*************
#vstack() / hstack()
#arr1 = np.array([1,2,3])
#arr2 = np.array([4,5,6])
#print(np.vstack((arr1,arr2)))
#print(np.hstack((arr1,arr2)))

#splitting:-----------
#print(np.split(arr,2)) divide it in 2 parts
#np.hsplit()
#np.vsplit()


#*************level6***************
#VECTORIZATION AND BROADCASTING:- 
#BROADCASTING:---- Broadcasting is the ability of NumPy to perform operations on arrays of different shapes by automatically expanding the smaller array to match the bigger one.
#VECTORIZATION:---  👉 Performing operations on entire arrays at once 👉 Without writing loops
# arr = np.array([100,200,300])
# ans_arr = arr*2
# print(ans_arr)
#condition for broadcasting:- (i). Broadcasting in NumPy works when corresponding dimensions (from right to left) 
#                                  are either equal or one of them is 1. Otherwise, broadcasting is not possible.



#***********level7****************
#HANDELING MISSING VALUES:---------
#np.isnan(arr)  write true if there is nan in array
#np.nan_to_num(arr,nan=100)  default 0 
#np.isinf(arr)  write true if there is any infinity number in array.




#IMPORTANT RULES:-----
#              (i). broadcasting:-- (4,5)
#                                   (5,) ==  4,5 
#                                            1,5  and corresponding values are same or one of them should be one :-- 5 ==5  and 4 == 1 here,there is one 1 so broadcasting is possible.
#              (ii). np.linspace(start,stop,num):-  so steps = (stop-start)/num-1  ====(10-0)/10-1 == 0
#              (iii). np.empty((3,3)) create an array without initializing its value
#               (iv).  np.diag([1,2,3,4])  create a diagonal matrix using the give list


# (v).  a = np.array([[1,2,3],
              # [4,5,6],
              # [7,8,9]])

# print(np.diag(a))
# 👉 It returns the main diagonal
# # [1 5 9]
# 1D input → make diagonal matrix
# 2D input → extract diagonal



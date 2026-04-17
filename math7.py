# ------------------------------------
# -- Numpy => Array Shape & ReShab --
# ------------------------------------
#Shap Returns A Tuple  Contains The Number Of Elemnts in Each Dimentions
# --------------------------------------------

import numpy as np 

my_array1 = np.array([1, 2 , 3 , 4])
print(my_array1.ndim)
print(my_array1.shape)

print("#" * 50)

my_array2 = np.array([[1, 2 , 3 , 4],[1, 2 , 3 , 4], [1, 2 , 3 , 4] ])
print(my_array2.ndim)
print(my_array2.shape)

print("#" * 50)

my_array3 = np.array([[[1, 2 , 3 , 4, 5],[1, 2 , 3 , 4, 5]],[[1, 2 , 3 , 4, 5], [1, 2 , 3 , 4, 5]]])
print(my_array3.ndim)
print(my_array3.shape)

print("#" * 50)

my_array4 = np.array([1, 2 , 3 , 4, 5, 6, 7, 8, 9, 10, 11, 12])
print(my_array4.ndim)
print(my_array4.shape)

reshaped_array4 = my_array4.reshape(3, 4) 
#reshaped_array4 = my_array4.reshape(here chose dimenional , Here Element4)
print(reshaped_array4.ndim)
print(reshaped_array4.shape)
print(reshaped_array4)

print("#" * 50)

my_array5 = np.array([[1, 2 , 3 , 4, 5, 6, 7, 8, 9, 10,],[1, 2 , 3 , 4, 5, 6, 7, 8, 9, 10,]])
print(my_array5.ndim)
print(my_array5.shape)

print("#" * 50)

# reshaped_array5 = my_array5.reshape(-1) 
# reshaped_array5 = my_array5.reshape(4, 5) 
reshaped_array5 = my_array5.reshape(3, 5, 2) 
print(reshaped_array5.ndim)
print(reshaped_array5.shape)
print(reshaped_array5)


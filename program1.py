import numpy as np

arr = np.random.randint(1,51,size=(6,6))
#here am taking the random matrix with the 1to 51 range and sizeis 6x6


print("\n orginal array",arr)
row_sum = arr.sum(axis = 1)#here adding the array element
col_sum = arr.sum(axis = 0)
row_mean = arr.mean(axis = 1)
col_mean= arr.mean(axis = 0)


print("\nsum ",row_sum)
print("\ncolumn sum",col_sum)
print("\nrow mean",row_mean)
print("\ncolumn mean",col_mean)

arr_mod = np.where(arr % 3 == 0, -1, arr)#here if the number is divided by 3 that will replace by -1
print("\nArray after replacing multiples of 3 with -1:\n", arr_mod)

diag_product = np.prod(np.diag(arr_mod))
print("\nDiagonal Product:", diag_product)
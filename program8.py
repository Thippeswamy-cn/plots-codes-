import numpy as np

#Create 10x10 array with numbers 1–100
arr = np.arange(1, 101).reshape(10, 10)
print("Original 10x10 Array:\n", arr)

#Extract even numbers
even_numbers = arr[arr % 2 == 0]
print("\nEven Numbers:\n", even_numbers)

#Slice specific row and column
row_5 = arr[4, :]      # 5th row (index 4 because 0-based indexing)
col_3 = arr[:, 2]      # 3rd column (index 2)
print("\n5th Row:\n", row_5)
print("\n3rd Column:\n", col_3)

#Replace border elements with 0
arr_with_border = arr.copy()
arr_with_border[0, :] = 0    
arr_with_border[-1, :] = 0       
arr_with_border[:, 0] = 0        
arr_with_border[:, -1] = 0     
print("\nArray after replacing border with 0:\n", arr_with_border)

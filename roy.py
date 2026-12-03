
import numpy as np

# 1. Create an array with linearly spaced elements from 0 to 9
arr = np.linspace(0, 9, 10, dtype=int)
print("Original Array:", arr)

# 2. Replace all odd numbers with -1 without modifying the original array
new_arr = arr.copy()
new_arr[new_arr % 2 != 0] = -1
print("Array after replacing odd numbers:", new_arr)

# 3. Convert the original 1-D array into a 2-D array with two rows
two_d_array = arr.reshape(2, 5)
print("2-D Array with two rows:")
print(two_d_array)

# 4. Find the sum of all even numbers in the original array
even_sum = np.sum(arr[arr % 2 == 0])
print("Sum of all even numbers:", even_sum)

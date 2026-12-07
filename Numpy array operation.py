## Numpy array operation
import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9]) ## ya array ha
print(f"Basic slicing {arr[2:7]}") ## is array sa 2 index sa start hoga or seven value tak jaya ga

print("With step ",arr[1:8:2]) ## is ma 2 sa start hoga or 8 tak ak ak chor ta huwa
print("Negative indexing ", arr[-3])

arr_2d = np.array([
    [1,2,3],## ya 0 row ha 
    [4,5,6], ## ya first row ha is ka is ka value 2 [4=0 5=1 6=2] to 6 print hoga
    [7,8,9]])
print(f"Specific element {arr_2d[1,2]}") # is ma 1 first row ha or 2 ka value ha
print(f"Entire row : {arr_2d[1]}")
print(f"Entire row : {arr_2d[:,1]}")

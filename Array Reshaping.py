import numpy as np


arr=np.arange(12) ## arange python ma range keta ra ha
print(arr)

reshaped=arr.reshape((3,4))
print(reshaped)

flattened = reshaped.flatten() ## flattened wapas same dekha ta ha
print(flattened)

ravel=reshaped.ravel() ## ravel copy kar ta ha 
print(ravel)

## Transpose
transpose =  reshaped.T
print(transpose)
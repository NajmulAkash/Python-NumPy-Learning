import numpy as np
# a=np.array([1,2,3]) # is array ma 3 value ha
# b=np.array([4,5,6]) # is array ma 3 value ha
# c=np.array([7,8,9]) # is array ma 3 value ha
# ## is leya ham a.shape==b.shape kara ga to True a ya ga 
# ## lakin ham kese ak array ma or ak value add kara to false a ya ga
# print(f"compatiblity shapes {a.shape == b.shape}")

original=np.array([[1,2],[3,4]])
new_row=np.array([[5,6],[7,8]])

with_new_row=np.vstack((original,new_row))
print(with_new_row)
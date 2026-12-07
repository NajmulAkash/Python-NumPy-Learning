## Sorting 
import numpy as np
unsorted = np.array([3,1,4,1,5,9,2,6])
print(f"Sorted array{np.sort(unsorted)}") ## np.sort array ka values ko tarteb sa lata ha

## Filter

numbers=np.array([1,2,3,4,5,6,7,8,9])
even_number=numbers[numbers % 2 == 0]
print(f"Even Number {even_number}")

## Filter with mask

mask= numbers > 5 ##ouper wala array sa 5 sa jo bara ha wo mask ma store hoga
print(f"Number greater then 5 {numbers[mask]}") ## ab mask print keya ha
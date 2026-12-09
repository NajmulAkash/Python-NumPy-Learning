## Data structure:[Restaurant_id, 2021, 2022, 2023, 2024]
import numpy as np
sales_data=np.array([
    [1, 150000, 180000, 220000, 250000 ], # paradise biryani
    [2, 120000, 140000, 160000, 190000 ], # Burger point
    [3, 200000, 140000, 260000, 300000 ], # Pizza hub
    [4, 180000, 200000, 300000, 330000 ], # beijing bites
    [5, 450000, 420000, 309000, 245000 ]  # Chai point
])
print("===== Najmul Sales analysis =====")
## .shape karna sa row or column pata chalta ha
## 5 row ha or 5 column ha
print(f"Sales data shape : {sales_data.shape}")## output (5,5)
## first 3 row lana kaleya  [0:3]
print(f"\n Sample data for 1st 3 restaurant:\n{sales_data[0:3]}")
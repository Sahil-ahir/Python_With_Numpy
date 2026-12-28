# <p>Finish 'society_water.ipynb' by finding heavy users: build `heavy = water_kl > 35`,
#  print how many readings `water_kl[heavy]` selects, print the month names and flat 
# numbers of those readings from the one-argument `np.where(heavy)`, and create 
# `capped_kl` with the three-argument `np.where(water_kl > 35, 35, water_kl)`. 
# Assert that the largest value of `capped_kl` is 35, run Restart & Run All 
# and submit. Hint: One-argument `np.where()` returns a tuple of row and 
# column index arrays.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))
flat_no = np.arange(101, 121)
months = [
    "April", "May", "June", "July",
    "August", "September", "October", "November",
    "December", "January", "February", "March"
]

heavy = water_kl > 35

print("Number of Heavy Readings (> 35):", water_kl[heavy].size)

row_indices, col_indices = np.where(heavy)

print("Month Names:")
print([months[i] for i in row_indices])

print("Flat Numbers:")
print(flat_no[col_indices])

capped_kl = np.where(water_kl > 35, 35, water_kl)

print("Largest Value in Capped KL:", capped_kl.max())

assert capped_kl.max() == 35

print("All assert checks passed!")

# <p>Pick an audit sample in 'society_water.ipynb' with fancy indexing:
#  use a list of column positions for flats 103, 110, 115 and 120 and a 
# list of row positions for April, September and March to build `audit_sample`
#  of shape (3, 4). Print it with the matching month names from `months` and
#  flat numbers from `flat_no`. Hint: Index the rows first and then the 
# columns on the result, because two lists in one index pair up element 
# by element.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))
flat_no = np.arange(101, 121)
months = [
    "April", "May", "June", "July",
    "August", "September", "October", "November",
    "December", "January", "February", "March"
]

flat_positions = [2, 9, 14, 19]

month_positions = [0, 5, 11]

audit_sample = water_kl[month_positions][:, flat_positions]

print("Audit Sample:")
print(audit_sample)

print("==============================")

print("Month Names:")
print([months[i] for i in month_positions])

print("Flat Numbers:")
print(flat_no[flat_positions])

print("==============================")

print("Shape:", audit_sample.shape)

assert audit_sample.shape == (3, 4)
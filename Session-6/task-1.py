# <p>Generate the water-use register of a fictional housing society in
#  'society_water.ipynb': after `np.random.seed(42)`, create `water_kl`
#  with `np.random.randint(8, 41, size=(12, 20))` for 12 months (April to March)
#  by 20 flats, `flat_no` with `np.arange(101, 121)` and `months` with the
#  12 month names. Then use basic and negative indexing to print the March
#  reading of flat 120, the whole April row and the full-year readings of 
# flat 105. Hint: Months are rows, flats are columns, and flat 105 is
#  column 4.</p>

import numpy as np

np.random.seed(42)

water_kl = np.random.randint(8, 41, size=(12, 20))

flat_no = np.arange(101, 121)

months = [
    "April", "May", "June", "July",
    "August", "September", "October", "November",
    "December", "January", "February", "March"
]

print("Water Consumption Register")
print("==========================")

print("Water Consumption Data:")
print(water_kl)

print("\nFlat Numbers:")
print(flat_no)

print("\nMonths:")
print(months)

print("\nMarch Reading of Flat 120:")
print(water_kl[-1, -1])

print("\nWhole April Row:")
print(water_kl[0, :])

print("\nFull Year Readings of Flat 105:")
print(water_kl[:, 4])
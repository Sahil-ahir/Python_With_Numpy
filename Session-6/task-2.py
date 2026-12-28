# <p>Cut seasonal views in 'society_water.ipynb' with slicing: 
# `monsoon` (July to October, all flats), `first_quarter` (April to June,
#  first 10 flats), `alternate_months` (every second month, using a step)
#  and `reversed_flats` (flat order reversed with `::-1`). Assert their 
# shapes are (4, 20), (3, 10), (6, 20) and (12, 20). Hint: April is row 
# 0, so July is row 3.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

monsoon = water_kl[3:7, :]
first_quarter = water_kl[0:3, 0:10]
alternate_months = water_kl[::2, :]
reversed_flats = water_kl[:, ::-1]

print("Monsoon Data:")
print(monsoon)
print("Shape:", monsoon.shape)

print("\nFirst Quarter Data:")
print(first_quarter)
print("Shape:", first_quarter.shape)

print("\nAlternate Months:")
print(alternate_months)
print("Shape:", alternate_months.shape)

print("\nReversed Flats:")
print(reversed_flats)
print("Shape:", reversed_flats.shape)


assert monsoon.shape == (4, 20)
assert first_quarter.shape == (3, 10)
assert alternate_months.shape == (6, 20)
assert reversed_flats.shape == (12, 20)

print("\nAll assertions passed successfully!")
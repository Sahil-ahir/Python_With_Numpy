# <p>Finish 'auto_trips_ops.ipynb' by comparing three tariff plans with broadcasting: 
# reshape `distance_km` to (500, 1), build `rate_per_km` as `np.array([10, 12, 14]).
# reshape(1, 3)` and `base_fare` as `np.array([[30, 20, 10]])`, and create `plan_fares`
#  of shape (500, 3). Print the total revenue of each plan with `plan_fares.sum(axis=0)
# `, assert the shape, run Restart & Run All and submit. Hint: A (500, 1) array and a 
# (1, 3) array broadcast to (500, 3).</p>

import numpy as np

np.random.seed(42)
distance_km = np.random.rand(500) * 24 + 1

distance_col = distance_km.reshape(500, 1)

rate_per_km = np.array([10, 12, 14]).reshape(1, 3)

base_fare = np.array([[30, 20, 10]])

plan_fares = base_fare + distance_col * rate_per_km

print("Plan Fares Shape:", plan_fares.shape)

print("Total Revenue of Each Plan:", plan_fares.sum(axis=0))

assert plan_fares.shape == (500, 3)
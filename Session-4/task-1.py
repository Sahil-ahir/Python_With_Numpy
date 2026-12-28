# <p>Generate a dataset of 500 trips for a fictional Ahmedabad auto-rickshaw 
# operator in 'auto_trips_ops.ipynb' after `np.random.seed(42)`: `trip_id` 
# from 1 to 500, `distance_km` as `np.random.rand(500) * 24 + 1`, `wait_min`
#  with `np.random.randint(0, 16, 500)`, `hour` with `np.random.randint(6, 24, 500)` 
# and `surge_level` with `np.random.randint(0, 4, 500)`. Print the shape of each 
# array.</p>

import numpy as np 

np.random.seed(42)

trip_id = np.arange(1, 501)

distance_km = np.random.rand(500) * 24 + 1

wait_min = np.random.randint(0, 16, 500)

hour = np.random.randint(6, 24, 500)

surge_level = np.random.randint(0, 4, 500)

print("Trip ID Shape:", trip_id.shape)
print("Distance Shape:", distance_km.shape)
print("Wait Time Shape:", wait_min.shape)
print("Hour Shape:", hour.shape)
print("Surge Level Shape:", surge_level.shape)
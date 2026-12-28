# <p>Calculate `fare_inr` in 'auto_trips_ops.ipynb' as `(20 + 12 * distance_km + 
# 1.5 * wait_min) * 1.1 ** surge_level`, then `driver_pay` as `fare_inr - fare_inr / 5`
#  after a 20% commission, and `zone` with `distance_km // 5` and `km_in_zone` with 
# `distance_km % 5`. Print the first 5 values of each. Constraint: Do not use any
#  loop.</p>

import numpy as np 

np.random.seed(42)

trip_id = np.arange(1, 501)

distance_km = np.random.rand(500) * 24 + 1

wait_min = np.random.randint(0, 16, 500)

hour = np.random.randint(6, 24, 500)

surge_level = np.random.randint(0, 4, 500)

fare_inr = (20 + 12 * distance_km + 1.5 * wait_min) * 1.1 ** surge_level

driver_pay = fare_inr - fare_inr / 5

zone = distance_km // 5

km_in_zone = distance_km % 5

print("Fare:", fare_inr[:5])
print("Driver Pay:", driver_pay[:5])
print("Zone:", zone[:5])
print("KM in Zone:", km_in_zone[:5])
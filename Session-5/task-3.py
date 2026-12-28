# <p>Calculate the straight-line distance in km for 10 
# fictional auto trips in 'auto_trips_stats.ipynb' with
#  the haversine formula. After `np.random.seed(5)`, build
#  `pickup_lat`, `drop_lat` as `22.95 + 0.15 * np.random.rand(10)` 
# and `pickup_lon`, `drop_lon` as `72.50 + 0.15 * np.random.rand(10)`,
#  convert with `np.radians()`, and use `np.sin()`, `np.cos()`,
#  `np.arcsin()` and `np.sqrt()` with Earth radius 6371. 
# Also assert `np.degrees(np.arcsin(0.5))` is close to 30
#  and `np.tan(np.radians(45))` is close to 1. Hint: 
# `a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2`, 
# distance = `2 * 6371 * np.arcsin(np.sqrt(a))`.</p>

import numpy as np

np.random.seed(5)

pickup_lat = 22.95 + 0.15 * np.random.rand(10)
drop_lat = 22.95 + 0.15 * np.random.rand(10)
pickup_lon = 72.50 + 0.15 * np.random.rand(10)
drop_lon = 72.50 + 0.15 * np.random.rand(10)

lat1 = np.radians(pickup_lat)
lat2 = np.radians(drop_lat)
lon1 = np.radians(pickup_lon)
lon2 = np.radians(drop_lon)

dlat = lat2 - lat1
dlon = lon2 - lon1

a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
earth_radius_km = 6371
distance = 2 * earth_radius_km * np.arcsin(np.sqrt(a))

assert np.isclose(np.degrees(np.arcsin(0.5)), 30)
assert np.isclose(np.tan(np.radians(45)), 1)

print("Straight-line distances (km):", distance)
print("All assert checks passed!")

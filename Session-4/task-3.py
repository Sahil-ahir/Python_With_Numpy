# <p>Create five Boolean masks in 'auto_trips_ops.ipynb': `long_trip` (`distance_km > 
# 15`), `short_trip` (`distance_km <= 3`), `no_wait` (`wait_min == 0`), `surged`
#  (`surge_level != 0`) and `peak_hour` (hour 8 to 10 or 17 to 20), built with 
# `np.logical_and()` and `np.logical_or()`. Print each mask's count with `.sum()`, 
# plus the number of `long_trip` trips that are not `peak_hour`, using `np.logical_not()`
# .</p>

import numpy as np

np.random.seed(42)

distance_km = np.random.rand(500) * 24 + 1
wait_min = np.random.randint(0, 16, 500)
hour = np.random.randint(6, 24, 500)
surge_level = np.random.randint(0, 4, 500)

long_trip = distance_km > 15

short_trip = distance_km <= 3

no_wait = wait_min == 0

surged = surge_level != 0

morning_peak = np.logical_and(hour >= 8, hour <= 10)

evening_peak = np.logical_and(hour >= 17, hour <= 20)

peak_hour = np.logical_or(morning_peak, evening_peak)

print("Long Trips:", long_trip.sum())
print("Short Trips:", short_trip.sum())
print("No Wait Trips:", no_wait.sum())
print("Surged Trips:", surged.sum())
print("Peak Hour Trips:", peak_hour.sum())

long_not_peak = np.logical_and(long_trip, np.logical_not(peak_hour))

print("Long Trips Not During Peak Hours:", long_not_peak.sum())
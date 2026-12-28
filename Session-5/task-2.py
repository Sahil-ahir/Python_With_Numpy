# <p>Create `log_fare` with `np.log()`, `log10_fare` with `np.log10()` and
#  `root_dist` with `np.sqrt(distance_km)` in 'auto_trips_stats.ipynb', then 
# rebuild the fares with `np.exp(log_fare)` and assert it matches `fare_fn` 
# using `np.allclose()`. Print the `np.max()` of `fare_fn`, `log_fare` and 
# `log10_fare`. Hint: `np.log()` is the natural logarithm, and `np.log10()` 
# is base 10.</p>

import numpy as np

np.random.seed(42)

trip_id = np.arange(1, 501)
distance_km = np.random.rand(500) * 24 + 1
wait_min = np.random.randint(0, 16, 500)
hour = np.random.randint(6, 24, 500)
surge_level = np.random.randint(0, 4, 500)

fare_fn = np.multiply(
    np.add(
        20,
        np.add(np.multiply(12, distance_km), np.multiply(1.5, wait_min)),
    ),
    np.power(1.1, surge_level),
)

log_fare = np.log(fare_fn)
log10_fare = np.log10(fare_fn)
root_dist = np.sqrt(distance_km)

rebuilt_fares = np.exp(log_fare)
assert np.allclose(rebuilt_fares, fare_fn)

print("Max Fare:", np.max(fare_fn))
print("Max Log Fare:", np.max(log_fare))
print("Max Log10 Fare:", np.max(log10_fare))

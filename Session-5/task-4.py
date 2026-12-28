# <p>Finish 'auto_trips_stats.ipynb' with a fare summary of `fare_fn`: 
# the mean rounded to 2 decimals with `np.round()`, `np.median()`, 
# `np.std()` with `ddof=0`, `np.var()`, the minimum rounded down with
#  `np.floor()`, `np.max()`, `np.sum()`, the 25th, 50th, 75th and 90th 
# `np.percentile()` with the 90th rounded up by `np.ceil()`, `np.cumsum()` 
# of `fare_fn.reshape(25, 20).sum(axis=1)` and `np.prod()` of `[1.05, 1.10, 1.08]`
#  yearly fare hikes. Run Restart & Run All and submit.</p>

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

mean_fare = np.round(np.mean(fare_fn), 2)
median_fare = np.median(fare_fn)
std_fare = np.std(fare_fn, ddof=0)
var_fare = np.var(fare_fn)
min_fare_floor = np.floor(np.min(fare_fn))
max_fare = np.max(fare_fn)
total_fare = np.sum(fare_fn)

p25, p50, p75, p90 = np.percentile(fare_fn, [25, 50, 75, 90])
p90_ceil = np.ceil(p90)

cumulative_batch_fares = np.cumsum(fare_fn.reshape(25, 20).sum(axis=1))

yearly_hikes = np.array([1.05, 1.10, 1.08])
compounded_hike = np.prod(yearly_hikes)

print("Mean Fare (rounded):", mean_fare)
print("Median Fare:", median_fare)
print("Std Dev Fare (ddof=0):", std_fare)
print("Variance Fare:", var_fare)
print("Min Fare (floored):", min_fare_floor)
print("Max Fare:", max_fare)
print("Total Fare Sum:", total_fare)
print("Percentiles (25th, 50th, 75th):", p25, p50, p75)
print("90th Percentile (ceiled):", p90_ceil)
print("Cumulative Sum (25x20 batch totals):", cumulative_batch_fares)
print("Compounded 3-Year Fare Hike Factor:", compounded_hike)

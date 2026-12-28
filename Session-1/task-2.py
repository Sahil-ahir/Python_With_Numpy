# <p>Measure the speed-up of vectorisation in 'kirana_speed.ipynb':
# add 18% GST to every price once with a list comprehension (`gst_list`)
# and once with one array expression (`gst_arr = prices_arr * 1.18`),
# timing each with `time.perf_counter()`. Print both times in milliseconds
# and the speed-up ratio to one decimal place. Hint: Time each version three 
# times and keep the smallest, because the first run is often slower. Constraint:
# Do not use a loop or comprehension for the array version.</p>

import time
import numpy as np

prices_list = [5 + (i * 37) % 496 for i in range(200000)]
prices_arr = np.array(prices_list)

list_times = []

for i in range(3):
    start = time.perf_counter()
    gst_list = [p * 1.18 for p in prices_list]
    end = time.perf_counter()
    list_times.append(end - start)

arr_times = []

for i in range(3):
    start = time.perf_counter()
    gst_arr = prices_arr * 1.18
    end = time.perf_counter()
    arr_times.append(end - start)

list_ms = min(list_times) * 1000
arr_ms = min(arr_times) * 1000

speedup = list_ms / arr_ms

print("List time (ms):", round(list_ms, 2))
print("Array time (ms):", round(arr_ms, 2))
print("Speed-up ratio:", round(speedup, 1))


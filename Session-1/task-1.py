# <p>Build the stock data for a fictional kirana store in a notebook named 
# 'kirana_speed.ipynb': create the Python list `prices_list` with `[5 + (i * 37)
# % 496 for i in range(200000)]`, then create the array `prices_arr` from it with
# `np.array()`. Print `len(prices_list)`, `prices_arr.size` and `prices_arr.sum()`
# to show that both hold the same 200,000 prices.</p>

import numpy as np

prices_list = [5 + (i * 37) % 496 for i in range(200000)]
prices_arr = np.array(prices_list)

print(len(prices_list))

print(prices_arr.size)

print(prices_arr.sum())
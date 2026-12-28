# <p>Create a memory comparison in 'kirana_speed.ipynb' for the same 200,000 prices:
#  the total bytes of `prices_list` (its own size plus the size of every item),
#  `prices_arr.nbytes`, and the `nbytes` of `prices_small`, built with 
# `np.array(prices_list, dtype=np.int16)`. Print the three values and how many
#  times bigger the list is than `prices_small`. Hint: Use `sys.getsizeof(prices_list) 
# + sum(sys.getsizeof(p) for p in prices_list)` for the list.</p>

import sys
import numpy as np

prices_list = [5 + (i * 37) % 496 for i in range(200000)]
prices_arr = np.array(prices_list)

list_memory = sys.getsizeof(prices_list) + sum(sys.getsizeof(p) for p in prices_list)

array_memory = prices_arr.nbytes

prices_small = np.array(prices_list, dtype=np.int16)

small_memory = prices_small.nbytes

print("List Memory:", list_memory, "bytes")
print("Array Memory:", array_memory, "bytes")
print("Small Array Memory:", small_memory, "bytes")

ratio = list_memory / small_memory

print("List is", round(ratio, 1), "times bigger than Small Array")
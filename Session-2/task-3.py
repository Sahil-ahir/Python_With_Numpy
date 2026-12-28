# <p>Create the fee arrays in 'coaching_arrays.ipynb': `fee_slabs` with 
# `np.linspace(1000, 5000, 5)`, `late_fee_ladder` with `np.logspace
# (0, 4, 5, base=2)` (late fee in rupees per day), and `fee_inr`, 
# the fee of each of the 40 students drawn from `fee_slabs` with 
# `np.random.choice()`. Print `fee_slabs` and `late_fee_ladder` 
# in full and the shape of `fee_inr`.</p>

import numpy as np 

fee_slabs = np.linspace(1000, 5000, 5)

late_fee_ladder = np.logspace(0, 4, 5, base = 2)

fee_inr = np.random.choice(fee_slabs, size = 40)

print("Fee Slabs: ", fee_slabs)
print("Late Fee Ladder: ", late_fee_ladder)
print("Fee In INR: ", fee_inr.shape)
# <p>Finish 'coaching_attributes.ipynb' by padding the fee list for a bigger batch 
# of 45 seats: create `seat_fees` with `np.resize(fee_inr, (45,))` and `fee_copy`
#  from `fee_inr.copy()` enlarged with `fee_copy.resize(45, refcheck=False)`. 
# Print `size` and `nbytes` of both, and assert that the 5 extra seats repeat 
# the first 5 fees in `seat_fees` but are 0 in `fee_copy`. Run Restart & Run 
# All and submit.</p>

import numpy as np

np.random.seed(42)
fee_inr = np.random.choice(np.linspace(1000, 5000, 5), size=40)

seat_fees = np.resize(fee_inr, (45,))

fee_copy = fee_inr.copy()
fee_copy.resize(45, refcheck=False)

print("Size:", seat_fees.size)
print("Nbytes:", seat_fees.nbytes)

print("Size:", fee_copy.size)
print("Nbytes:", fee_copy.nbytes)

assert np.array_equal(seat_fees[40:], fee_inr[:5])

assert np.all(fee_copy[40:] == 0)

print("All assert checks passed!")
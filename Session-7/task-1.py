# <p>Open 'society_water_manip.ipynb' with `water_kl` (12 x 20) from your
# 'society_water.ipynb' notebook, create Wing B readings `water_b` with
# `np.random.randint(8, 41, size=(12, 15))` after `np.random.seed(7)`,
# and merge both wings into `society_all` of shape (12, 35) with
# `np.hstack()`. Assert it equals `np.concatenate((water_kl, water_b), axis=1)`
# using `np.array_equal()`. Hint: If you missed the last session, build
# `water_kl` with `np.random.seed(42)` and `np.random.randint(8, 41, size=(12, 20))`.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)
water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_kl, water_b))

print("Wing A (water_kl) shape:", water_kl.shape)
print("Wing B (water_b) shape:", water_b.shape)
print("Merged Society (society_all) shape:", society_all.shape)
print("\nMerged Society Data:")
print(society_all)

assert society_all.shape == (12, 35)
assert np.array_equal(society_all, np.concatenate((water_kl, water_b), axis=1))

print("\nAll assertions passed successfully!")

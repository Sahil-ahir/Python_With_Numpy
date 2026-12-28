# <p>Create a dirty meter register in 'society_water_clean.ipynb': rebuild
# `society_all` (12 x 35) from your 'society_water_manip.ipynb' notebook as
# floats using `np.array(society_all, dtype=float)` into `society_dirty`,
# then after `np.random.seed(3)` set readings to `np.nan` where
# `np.random.rand(12, 35) < 0.05` and set three readings of your choice to
# `np.inf`. Print the counts from `np.isnan()`, `np.isinf()` and
# `np.isfinite()` and assert the three counts add up to 420. Hint: If you
# missed the last sessions, hstack a (12, 20) array (seed 42,
# `randint(8, 41)`) and a (12, 15) array (seed 7, same range).</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)
water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_kl, water_b))
society_dirty = np.array(society_all, dtype=float)

np.random.seed(3)
society_dirty[np.random.rand(12, 35) < 0.05] = np.nan

society_dirty[1, 5] = np.inf
society_dirty[4, 15] = np.inf
society_dirty[8, 28] = np.inf

nan_count = int(np.sum(np.isnan(society_dirty)))
inf_count = int(np.sum(np.isinf(society_dirty)))
finite_count = int(np.sum(np.isfinite(society_dirty)))

print("society_dirty shape:", society_dirty.shape, "| dtype:", society_dirty.dtype)
print("NaN count (np.isnan):", nan_count)
print("Inf count (np.isinf):", inf_count)
print("Finite count (np.isfinite):", finite_count)
print("Total count:", nan_count + inf_count + finite_count)

assert society_dirty.shape == (12, 35)
assert nan_count + inf_count + finite_count == 420

print("\nAll assertions passed successfully!")

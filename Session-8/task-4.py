# <p>Finish 'society_water_clean.ipynb' with a bill-slab array: create
# `slab` from `flat_total` with nested `np.where()` (1 if the yearly total
# is below 250, 2 if below 320, otherwise 3), print
# `np.unique(slab, return_counts=True)`, the flat numbers in slab 3 using
# `np.nonzero(slab == 3)`, and `np.any(slab == 3)`, and assert
# `np.all(np.isfinite(society_clip))`. Run Restart & Run All and submit.</p>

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

society_dirty = np.where(np.isinf(society_dirty), np.nan, society_dirty)
col_means = np.nanmean(society_dirty, axis=0)
society_clean = np.where(np.isnan(society_dirty), col_means, society_dirty)

flat_no_all = np.concatenate((np.arange(101, 121), np.arange(201, 216)))
society_clip = np.clip(society_clean, 8, 40)
flat_total = society_clip.sum(axis=0)

slab = np.where(flat_total < 250, 1, np.where(flat_total < 320, 2, 3))

print("Slab counts (np.unique):", np.unique(slab, return_counts=True))

slab3_indices = np.nonzero(slab == 3)[0]
print("Flat numbers in slab 3:", flat_no_all[slab3_indices])
print("Any flat in slab 3 (np.any):", np.any(slab == 3))

assert np.all(np.isfinite(society_clip))

print("\nAll assertions passed successfully!")

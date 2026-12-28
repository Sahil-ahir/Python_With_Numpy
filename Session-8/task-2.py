# <p>Repair `society_dirty` in 'society_water_clean.ipynb': turn every
# `np.inf` into `np.nan` with `np.where(np.isinf(...), np.nan, ...)`, print
# `np.mean()` of the whole array and then `np.nanmean()`, `np.nanstd()` with
# `ddof=0` and `np.nansum()`, and fill each missing reading with the
# `np.nanmean(..., axis=0)` of its flat to create `society_clean`. Assert
# that `np.isnan(society_clean).any()` is False. Hint:
# `np.where(np.isnan(x), col_means, x)` broadcasts a (35,) array across all
# 12 rows.</p>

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

print("np.mean(society_dirty):", np.mean(society_dirty))
print("np.nanmean(society_dirty):", np.nanmean(society_dirty))
print("np.nanstd(society_dirty, ddof=0):", np.nanstd(society_dirty, ddof=0))
print("np.nansum(society_dirty):", np.nansum(society_dirty))

col_means = np.nanmean(society_dirty, axis=0)
society_clean = np.where(np.isnan(society_dirty), col_means, society_dirty)

print("\nsociety_clean shape:", society_clean.shape)
print("Any NaN remaining in society_clean:", np.isnan(society_clean).any())

assert not np.isnan(society_clean).any()

print("\nAll assertions passed successfully!")

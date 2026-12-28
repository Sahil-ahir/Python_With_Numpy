# <p>Rank the flats in 'society_water_clean.ipynb': create `flat_no_all` as
# flats 101 to 120 followed by 201 to 215, clip `society_clean` to the
# range 8 to 40 with `np.clip()` into `society_clip`, calculate
# `flat_total = society_clip.sum(axis=0)`, and print the 5 highest totals
# from `np.sort()` and the flat numbers of those 5 flats using
# `np.argsort()`. Hint: `np.argsort(flat_total)[::-1][:5]` gives the
# positions of the 5 largest totals.</p>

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

top5_totals = np.sort(flat_total)[::-1][:5]
top5_positions = np.argsort(flat_total)[::-1][:5]
top5_flats = flat_no_all[top5_positions]

print("Top 5 highest totals (np.sort):", top5_totals)
print("Top 5 flat numbers (np.argsort):", top5_flats)

assert flat_no_all.shape == (35,)
assert society_clip.min() >= 8 and society_clip.max() <= 40
assert np.allclose(flat_total[top5_positions], top5_totals)

print("\nAll assertions passed successfully!")

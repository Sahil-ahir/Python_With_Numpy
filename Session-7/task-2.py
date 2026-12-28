# <p>Compare stacking with concatenation in 'society_water_manip.ipynb':
# after `np.random.seed(8)`, create `electricity_kwh` with
# `np.random.randint(100, 401, size=(12, 20))`, then `usage_rows` with
# `np.vstack()` (24, 20) and `usage_cube` with `np.dstack()` (12, 20, 2)
# of `water_kl` and `electricity_kwh`. Assert the shapes, that `usage_rows`
# equals `np.concatenate(..., axis=0)`, and that `usage_cube` has `ndim` 3
# while the inputs have 2.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(8)
electricity_kwh = np.random.randint(100, 401, size=(12, 20))

usage_rows = np.vstack((water_kl, electricity_kwh))
usage_cube = np.dstack((water_kl, electricity_kwh))

print("water_kl shape:", water_kl.shape, "| ndim:", water_kl.ndim)
print("electricity_kwh shape:", electricity_kwh.shape, "| ndim:", electricity_kwh.ndim)
print("usage_rows shape:", usage_rows.shape, "| ndim:", usage_rows.ndim)
print("usage_cube shape:", usage_cube.shape, "| ndim:", usage_cube.ndim)

assert usage_rows.shape == (24, 20)
assert usage_cube.shape == (12, 20, 2)
assert np.array_equal(usage_rows, np.concatenate((water_kl, electricity_kwh), axis=0))
assert usage_cube.ndim == 3
assert water_kl.ndim == 2 and electricity_kwh.ndim == 2

print("\nAll assertions passed successfully!")

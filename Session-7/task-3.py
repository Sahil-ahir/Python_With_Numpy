# <p>Split `society_all` in 'society_water_manip.ipynb' by flats into five
# equal blocks of 7 flats with `np.split(society_all, 5, axis=1)`, and into
# four uneven blocks with `np.array_split(society_all, 4, axis=1)`. Print
# the shape of every block and assert that the last `np.array_split()` block
# has 8 flats. Hint: `np.split()` raises an error when the parts cannot be
# equal, but `np.array_split()` accepts it.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)
water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_kl, water_b))

equal_blocks = np.split(society_all, 5, axis=1)
uneven_blocks = np.array_split(society_all, 4, axis=1)

print("Equal blocks with np.split(society_all, 5, axis=1):")
for i, block in enumerate(equal_blocks, start=1):
    print(f"  Block {i} shape: {block.shape}")

print("\nUneven blocks with np.array_split(society_all, 4, axis=1):")
for i, block in enumerate(uneven_blocks, start=1):
    print(f"  Block {i} shape: {block.shape}")

assert len(equal_blocks) == 5
assert all(block.shape == (12, 7) for block in equal_blocks)
assert len(uneven_blocks) == 4
assert uneven_blocks[-1].shape[1] == 8

print("\nAll assertions passed successfully!")

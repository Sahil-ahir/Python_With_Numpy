# <p>Open a new notebook 'coaching_attributes.ipynb' and rebuild `marks`, 
# `retest_marks` and `fee_inr` from your 'coaching_arrays.ipynb' notebook. 
# Print a table of `ndim`, `shape`, `size`, `dtype`, `itemsize` and `nbytes` 
# for the three arrays, and assert that `nbytes` equals `size * itemsize`
#  for each. Hint: If you missed the last session, build `marks` with `np.random.seed(42)` and `np.random.randint(35, 101, size=(40, 5))`, `retest_marks` by adding `np.random.randn(40, 5) * 3`, and `fee_inr` with `np.random.choice(np.linspace(1000, 5000, 5), size=40)`.</p>

import numpy as np

np.random.seed(42)

marks = np.random.randint(35, 101, size=(40, 5))

retest_marks = marks + np.random.randn(40, 5) * 3

fee_inr = np.random.choice(np.linspace(1000, 5000, 5), size=40)

print("Array Attributes")
print()

print("marks")
print("ndim:", marks.ndim)
print("shape:", marks.shape)
print("size:", marks.size)
print("dtype:", marks.dtype)
print("itemsize:", marks.itemsize)
print("nbytes:", marks.nbytes)

print("retest_marks")
print("ndim:", retest_marks.ndim)
print("shape:", retest_marks.shape)
print("size:", retest_marks.size)
print("dtype:", retest_marks.dtype)
print("itemsize:", retest_marks.itemsize)
print("nbytes:", retest_marks.nbytes)

print("fee_inr")
print("ndim:", fee_inr.ndim)
print("shape:", fee_inr.shape)
print("size:", fee_inr.size)
print("dtype:", fee_inr.dtype)
print("itemsize:", fee_inr.itemsize)
print("nbytes:", fee_inr.nbytes)

assert marks.nbytes == marks.size * marks.itemsize
assert retest_marks.nbytes == retest_marks.size * retest_marks.itemsize
assert fee_inr.nbytes == fee_inr.size * fee_inr.itemsize

print("All assert checks passed!")
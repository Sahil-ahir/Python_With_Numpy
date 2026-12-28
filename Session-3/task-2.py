# <p>Reshape the 40 x 5 `marks` in 'coaching_attributes.ipynb' into `marks_batches` 
# of shape (4, 10, 5) with `reshape()`, and into `marks_ravel` with `ravel()` and 
# `marks_flat` with `flatten()`. Prove with `assert` that setting element 0 of 
# `marks_ravel` to 0 changes `marks`, while the same change on `marks_flat` 
# does not, then restore the value. Hint: `ravel()` returns a view when it can,
#  but `flatten()` always returns a copy.</p>

import numpy as np

np.random.seed(42)

marks = np.random.randint(35, 101, size=(40, 5))

marks_batches = marks.reshape(4, 10, 5)

marks_ravel = marks.ravel()

marks_flat = marks.flatten()

print("Original Shape:", marks.shape)
print("Batches Shape:", marks_batches.shape)
print("Ravel Shape:", marks_ravel.shape)
print("Flatten Shape:", marks_flat.shape)

original_value = marks[0, 0]

marks_ravel[0] = 0

assert marks[0, 0] == 0

marks_flat[0] = 0

assert marks[0, 0] == 0

marks[0, 0] = original_value

print("All assert checks passed!")
print("Original value restored:", marks[0, 0])

# <p>Create the subject-wise views in 'coaching_attributes.ipynb': `marks_by_subject` 
# with `marks.T` (shape (5, 40)) and `marks_subject_batch` with `np.transpose(marks_batches, 
# (2, 0, 1))` (shape (5, 4, 10)). Print `ndim` and `shape` of both and assert the shapes. Hint: In `np.transpose`, the tuple says which old axis goes to each new position.</p>

import numpy as np

np.random.seed(42)
marks = np.random.randint(35, 101, size=(40, 5))
marks_batches = marks.reshape(4, 10, 5)

marks_by_subject = marks.T

marks_subject_batch = np.transpose(marks_batches, (2, 0, 1))

print("ndim:", marks_by_subject.ndim)
print("shape:", marks_by_subject.shape)

print("ndim:", marks_subject_batch.ndim)
print("shape:", marks_subject_batch.shape)

assert marks_by_subject.shape == (5, 40)
assert marks_subject_batch.shape == (5, 4, 10)

print("All assert checks passed!")
# <p>Build the blank register templates in 'coaching_arrays.ipynb': 
# `pass_mark_grid` as a 40 x 5 grid of 35s made with `np.ones()`, 
# `grace_marks` as 40 zeros with `np.zeros()`, `scratch` with
#  `np.empty((40, 5))`, and the 5 x 5 arrays `subject_picker` 
# with `np.eye(5)` and `subject_ids` with `np.identity(5)`. 
# Print every shape. Hint: `np.empty()` returns leftover memory
#  values, so never read it before you assign to it.</p>

import numpy as np

pass_mark_grid = np.ones((40, 5)) * 35

grace_marks = np.zeros(40)

scratch = np.empty((40, 5))

subject_picker = np.eye(5)

subject_ids = np.identity(5)

print("Pass Mark Grid:", pass_mark_grid.shape)
print("Grace Marks:", grace_marks.shape)
print("Scratch:", scratch.shape)
print("Subject Picker:", subject_picker.shape)
print("Subject IDs:", subject_ids.shape)

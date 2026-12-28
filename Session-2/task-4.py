# <p>Finish 'coaching_arrays.ipynb': call `np.random.seed(7)`, create
#  `retest_marks` by adding `np.random.randn(40, 5) * 3` to `marks`, 
# and create `lucky_draw` with `np.random.rand(40)` as raffle scores.
#  Add a last cell with `assert` checks that the shapes of `marks`, 
# `retest_marks` and `lucky_draw` are (40, 5), (40, 5) and (40,). Run
#  Restart & Run All and submit the notebook.</p>

import numpy as np

np.random.seed(42)
marks = np.random.randint(35, 101, size=(40, 5))

np.random.seed(42)
marks = np.random.randint(35, 101, size=(40, 5))

np.random.seed(7)

retest_marks = marks + np.random.randn(40, 5) * 3

lucky_draw = np.random.rand(40)

print("Retest Marks Shape:", retest_marks.shape)
print("Lucky Draw Shape:", lucky_draw.shape)

assert marks.shape == (40, 5)
assert retest_marks.shape == (40, 5)
assert lucky_draw.shape == (40,)

# <p>Finish 'society_water_manip.ipynb' by editing a safe copy: create
# `society_edit = society_all.copy()`, remove the 5th flat's column with
# `np.delete()`, insert a column of 20s for a new flat at position 4 with
# `np.insert()`, and append a 13th month row, a copy of the March row,
# with `np.append()`. Assert the shape is (13, 35) and `society_all` is
# unchanged, then set `peek = society_all.view()`, set `peek[0, 0] = 99`
# and assert `society_all[0, 0]` is 99. Hint: For `np.append(..., axis=0)`,
# pass the March row as 2D with `society_edit[-1:]`.</p>

import numpy as np

np.random.seed(42)
water_kl = np.random.randint(8, 41, size=(12, 20))

np.random.seed(7)
water_b = np.random.randint(8, 41, size=(12, 15))

society_all = np.hstack((water_kl, water_b))
society_original = society_all.copy()

society_edit = society_all.copy()
society_edit = np.delete(society_edit, 4, axis=1)
society_edit = np.insert(society_edit, 4, 20, axis=1)
society_edit = np.append(society_edit, society_edit[-1:], axis=0)

print("society_edit shape:", society_edit.shape)
print("society_edit new flat column (col 4):", society_edit[:, 4])
print("society_edit 13th month row matches March:", np.array_equal(society_edit[-1], society_edit[-2]))
print("society_all unchanged before view edit:", np.array_equal(society_all, society_original))

assert society_edit.shape == (13, 35)
assert np.array_equal(society_all, society_original)

peek = society_all.view()
peek[0, 0] = 99
assert society_all[0, 0] == 99

print("After peek[0, 0] = 99 -> society_all[0, 0]:", society_all[0, 0])
print("\nAll assertions passed successfully!")

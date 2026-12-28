# <p>Create the raw member data of a fictional gym in 'gym_numpy_case.ipynb'
# after `np.random.seed(11)`: `member_id` from 1 to 150, `age` with
# `np.random.randint(18, 61, 150)`, `plan_months` with
# `np.random.choice([1, 3, 6, 12], size=150, p=[0.4, 0.3, 0.2, 0.1])`,
# `monthly_fee` as floats chosen from 800, 1200 and 1500, and `visits` with
# `np.random.randint(0, 31, 150)`. Then damage the data by setting 8 random
# visits to -1 and 5 random fees to `np.nan`. Hint: Pick positions with
# `np.random.choice(150, size=8, replace=False)`.</p>

import numpy as np

np.random.seed(11)

member_id = np.arange(1, 151)
age = np.random.randint(18, 61, 150)
plan_months = np.random.choice([1, 3, 6, 12], size=150, p=[0.4, 0.3, 0.2, 0.1])
monthly_fee = np.random.choice([800.0, 1200.0, 1500.0], size=150)
visits = np.random.randint(0, 31, 150)

visit_damage_idx = np.random.choice(150, size=8, replace=False)
visits[visit_damage_idx] = -1

fee_damage_idx = np.random.choice(150, size=5, replace=False)
monthly_fee[fee_damage_idx] = np.nan

print("Total members:", member_id.size)
print("member_id range:", member_id[0], "to", member_id[-1])
print("age shape:", age.shape, "| min/max:", age.min(), age.max())
print("plan_months unique:", np.unique(plan_months))
print("monthly_fee dtype:", monthly_fee.dtype, "| NaN count:", np.sum(np.isnan(monthly_fee)))
print("visits dtype:", visits.dtype, "| -1 count:", np.sum(visits == -1))

assert member_id.shape == (150,)
assert np.issubdtype(monthly_fee.dtype, np.floating)
assert np.sum(visits == -1) == 8
assert np.sum(np.isnan(monthly_fee)) == 5

print("\nAll assertions passed successfully!")

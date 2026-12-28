# <p>Clean the gym arrays in 'gym_numpy_case.ipynb' into `visits_clean` and
# `fee_clean`: convert visits to float, turn the -1 values into `np.nan`,
# fill the missing visits and fees with the `np.nanmean()` of their valid
# values using `np.where()`, and round `visits_clean` with `np.round()`.
# Print how many values you repaired in each array and assert that
# `np.isnan()` finds nothing left. Constraint: Do not use pandas.</p>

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

visits_clean = visits.astype(float)
visits_clean = np.where(visits_clean == -1, np.nan, visits_clean)

fee_clean = monthly_fee.copy()

repaired_visits = int(np.sum(np.isnan(visits_clean)))
repaired_fees = int(np.sum(np.isnan(fee_clean)))

visits_clean = np.where(np.isnan(visits_clean), np.nanmean(visits_clean), visits_clean)
visits_clean = np.round(visits_clean)

fee_clean = np.where(np.isnan(fee_clean), np.nanmean(fee_clean), fee_clean)

print("Repaired visits:", repaired_visits)
print("Repaired fees:", repaired_fees)

assert not np.any(np.isnan(visits_clean)), "visits_clean still contains NaN values!"
assert not np.any(np.isnan(fee_clean)), "fee_clean still contains NaN values!"

print("\nAll assertions passed successfully!")
